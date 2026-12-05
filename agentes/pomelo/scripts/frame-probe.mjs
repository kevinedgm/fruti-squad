// Pomelo · sonda de rendimiento en tiempo de ejecución (navegador).
// Recoge deltas de requestAnimationFrame, long tasks, long animation frames (Chromium), layout shifts y heap
// (si el navegador lo expone) durante un escenario, y devuelve un resumen contra el presupuesto de frame.
//
// Navegador / Playwright:
//   const { createProbe } = await import('/ruta/frame-probe.mjs');
//   const probe = createProbe({ budgetMs: 1000 / 60 });
//   probe.start(); await escenario(); const informe = probe.stop();
// Node:
//   node frame-probe.mjs --selftest              comprueba summarize()
//   node frame-probe.mjs --summarize datos.json  resume { deltas, longTasks, budgetMs } capturados
//
// Lo que el navegador no soporta se lista en `unsupported`; nunca se rellena con valores inventados.

const LONG_TASK_MS = 50;

function percentile(sorted, p) {
  if (!sorted.length) return null;
  const rank = Math.ceil((p / 100) * sorted.length) - 1;
  return sorted[Math.min(sorted.length - 1, Math.max(0, rank))];
}
const round = (n) => (n == null ? null : Math.round(n * 100) / 100);

// Resume deltas de frame (ms) y long tasks (duraciones en ms) frente a un presupuesto.
// Frames perdidos: un delta de k presupuestos (redondeado) equivale a k−1 frames no presentados.
export function summarize({ deltas = [], longTasks = [], loafs = [], layoutShift = 0, heap = null, budgetMs = 1000 / 60, tolerance = 1.1, maxDroppedPct = 1 } = {}) {
  const sorted = [...deltas].sort((a, b) => a - b);
  const frames = deltas.length;
  const dropped = deltas.reduce((n, d) => n + Math.max(0, Math.round(d / budgetMs) - 1), 0);
  const droppedPct = frames ? (dropped / (frames + dropped)) * 100 : 0;
  const mean = frames ? deltas.reduce((a, b) => a + b, 0) / frames : null;
  const tbt = longTasks.reduce((s, d) => s + Math.max(0, d - LONG_TASK_MS), 0);
  const p95 = percentile(sorted, 95);
  return {
    budgetMs: round(budgetMs),
    frames,
    frameTime: { median: round(percentile(sorted, 50)), p95: round(p95), p99: round(percentile(sorted, 99)), max: round(sorted.at(-1) ?? null), mean: round(mean) },
    fpsMean: mean ? round(1000 / mean) : null,
    droppedFrames: dropped,
    droppedPct: round(droppedPct),
    longTasks: { count: longTasks.length, max: round(longTasks.length ? Math.max(...longTasks) : 0), totalBlockingTime: round(tbt) },
    longAnimationFrames: loafs.length,
    layoutShift: round(layoutShift),
    heap,
    withinBudget: frames > 0 && p95 <= budgetMs * tolerance && droppedPct <= maxDroppedPct && longTasks.length === 0,
  };
}

// Sonda para el navegador. `budgetMs` por defecto: 60 Hz. La frecuencia real se estima con la mediana de deltas.
export function createProbe({ budgetMs = 1000 / 60, tolerance = 1.1, maxDroppedPct = 1 } = {}) {
  let deltas = []; let longTasks = []; let loafs = []; let shift = 0;
  let rafId = null; let last; let observers = []; let heapStart = null; let running = false;
  const unsupported = [];
  const supported = (typeof PerformanceObserver !== 'undefined' && PerformanceObserver.supportedEntryTypes) || [];
  const heapNow = () => (typeof performance !== 'undefined' && performance.memory ? performance.memory.usedJSHeapSize : null);

  function observe(type, fn) {
    if (!supported.includes(type)) { unsupported.push(type); return; }
    const o = new PerformanceObserver((list) => list.getEntries().forEach(fn));
    o.observe({ type, buffered: false });
    observers.push(o);
  }
  function tick(t) {
    if (!running) return;
    if (last !== undefined) deltas.push(t - last);
    last = t;
    rafId = requestAnimationFrame(tick);
  }

  return {
    start() {
      if (running) return;
      deltas = []; longTasks = []; loafs = []; shift = 0; last = undefined; unsupported.length = 0;
      observe('longtask', (e) => longTasks.push(e.duration));
      observe('long-animation-frame', (e) => loafs.push(e.duration));
      observe('layout-shift', (e) => { if (!e.hadRecentInput) shift += e.value; });
      heapStart = heapNow();
      if (heapStart == null) unsupported.push('performance.memory');
      running = true;
      rafId = requestAnimationFrame(tick);
    },
    stop() {
      running = false;
      if (rafId != null) cancelAnimationFrame(rafId);
      observers.forEach((o) => o.disconnect()); observers = [];
      const heapEnd = heapNow();
      const heap = heapStart != null && heapEnd != null ? { startBytes: heapStart, endBytes: heapEnd, deltaBytes: heapEnd - heapStart } : null;
      const summary = summarize({ deltas, longTasks, loafs, layoutShift: shift, heap, budgetMs, tolerance, maxDroppedPct });
      const median = summary.frameTime.median;
      return {
        ...summary,
        env: {
          userAgent: typeof navigator !== 'undefined' ? navigator.userAgent : null,
          dpr: typeof devicePixelRatio !== 'undefined' ? devicePixelRatio : null,
          viewport: typeof innerWidth !== 'undefined' ? [innerWidth, innerHeight] : null,
          estimatedHz: median ? Math.round(1000 / median) : null,
        },
        unsupported: [...unsupported],
        raw: { deltas, longTasks },
      };
    },
  };
}

if (typeof window !== 'undefined') window.__frutiFrameProbe = { createProbe, summarize };

// --- CLI (Node)
const isMain = typeof process !== 'undefined' && process.argv?.[1] && decodeURI(import.meta.url) === `file://${process.argv[1]}`;
if (isMain) {
  const argv = process.argv.slice(2);
  if (argv.includes('--selftest')) {
    const b = 1000 / 60; let fails = 0;
    const check = (name, cond) => { console.log(`  ${cond ? '✅' : '❌'} ${name}`); if (!cond) fails++; };
    const smooth = summarize({ deltas: Array(120).fill(b), budgetMs: b });
    check('120 frames a presupuesto: 0 perdidos y dentro de presupuesto', smooth.droppedFrames === 0 && smooth.withinBudget);
    const jank = summarize({ deltas: [...Array(97).fill(b), 3 * b, 3 * b, 3 * b], budgetMs: b });
    check('3 frames de 50 ms: 6 perdidos', jank.droppedFrames === 6);
    check('jank: fuera de presupuesto (droppedPct > 1)', !jank.withinBudget && jank.droppedPct > 1);
    const lt = summarize({ deltas: Array(60).fill(b), longTasks: [80, 120], budgetMs: b });
    check('long tasks 80+120 ms: TBT 100 ms y fuera de presupuesto', lt.longTasks.totalBlockingTime === 100 && !lt.withinBudget);
    const hz120 = summarize({ deltas: Array(240).fill(1000 / 120), budgetMs: 1000 / 120 });
    check('120 Hz a su presupuesto: 0 perdidos', hz120.droppedFrames === 0 && hz120.withinBudget);
    const empty = summarize({});
    check('sin datos: no cuenta como dentro de presupuesto', empty.withinBudget === false && empty.frameTime.median === null);
    console.log(fails ? `\n${fails} comprobación(es) fallan.` : '\nselftest OK');
    process.exit(fails ? 1 : 0);
  } else if (argv[0] === '--summarize' && argv[1]) {
    const { readFileSync } = await import('node:fs');
    console.log(JSON.stringify(summarize(JSON.parse(readFileSync(argv[1], 'utf8'))), null, 2));
  } else {
    console.error('Uso: node frame-probe.mjs --selftest | --summarize <datos.json>   (en el navegador: import { createProbe })');
    process.exit(2);
  }
}
