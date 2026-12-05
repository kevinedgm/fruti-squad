#!/usr/bin/env node
// Pomelo · verificador estático de riesgos de rendimiento en CSS/JS/TS/Vue/Svelte/HTML.
// Uso: node check-perf.mjs <archivo|carpeta>… [--json]
// Son pistas deterministas, no un veredicto: el rendimiento se demuestra midiendo (frame-probe.mjs).
// Sale con código 1 si falla algún criterio bloqueante (❌).

import { readFileSync, readdirSync, statSync } from 'node:fs';
import { extname, join, relative } from 'node:path';

const EXTS = new Set(['.css', '.scss', '.less', '.js', '.mjs', '.cjs', '.ts', '.tsx', '.jsx', '.vue', '.svelte', '.html', '.htm']);
const LAYOUT = /^(width|height|min-width|max-width|min-height|max-height|top|left|right|bottom|inset|margin(-\w+)?|padding(-\w+)?|border(-\w+)?-width|font-size|line-height|flex-basis|grid-template-\w+|letter-spacing)$/;
const LAYOUT_JS = /\b(width|height|minWidth|maxWidth|minHeight|maxHeight|top|left|right|bottom|inset|margin\w*|padding\w*|fontSize|lineHeight|flexBasis)\s*:/;
const PAINT = /^(box-shadow|background-position|border-radius|backdrop-filter)$/;
const LAYOUT_READ = /\b(offsetTop|offsetLeft|offsetWidth|offsetHeight|clientWidth|clientHeight|clientTop|clientLeft|scrollTop|scrollLeft|scrollWidth|scrollHeight|innerText|getBoundingClientRect|getClientRects|getComputedStyle)\b/;
const STYLE_WRITE = /\.style\.|\.style\[|\.style\.setProperty|classList\.(add|remove|toggle|replace)|\.className\s*=|setAttribute\(\s*['"](style|class)/;

const args = process.argv.slice(2);
const asJson = args.includes('--json');
const inputs = args.filter((a) => !a.startsWith('--'));
if (!inputs.length) { console.error('Uso: check-perf.mjs <archivo|carpeta>… [--json]'); process.exit(2); }

function collect(p, out) {
  const st = statSync(p);
  if (st.isDirectory()) {
    for (const n of readdirSync(p)) if (n !== 'node_modules' && !n.startsWith('.')) collect(join(p, n), out);
  } else if (EXTS.has(extname(p).toLowerCase())) out.push(p);
  return out;
}
const files = inputs.flatMap((p) => collect(p, []));

// Quita comentarios conservando saltos de línea (para que los números de línea sigan valiendo).
const keepLines = (m) => m.replace(/[^\n]/g, ' ');
const strip = (s) => s
  .replace(/\/\*[\s\S]*?\*\//g, keepLines)
  .replace(/<!--[\s\S]*?-->/g, keepLines)
  .replace(/(^|[^:'"\\])\/\/[^\n]*/g, (m, pre) => pre + ' '.repeat(m.length - pre.length));

const lineOf = (src, idx) => src.slice(0, idx).split('\n').length;
// Devuelve el bloque entre la llave/paréntesis que abre en `open` y su cierre.
function block(src, open) {
  const o = src[open]; const c = o === '{' ? '}' : ')';
  let depth = 0;
  for (let i = open; i < src.length; i++) {
    if (src[i] === o) depth++;
    else if (src[i] === c && --depth === 0) return src.slice(open + 1, i);
  }
  return src.slice(open + 1);
}

const findings = []; // { id, level: 'error'|'warn', file, line, msg }
const add = (id, level, file, line, msg) => findings.push({ id, level, file, line, msg });
let anyMotion = false; let anyReduced = false;

for (const file of files) {
  const raw = readFileSync(file, 'utf8');
  const src = strip(raw);
  const rel = relative(process.cwd(), file) || file;
  const at = (re, fn) => { for (const m of src.matchAll(re)) fn(m, lineOf(src, m.index)); };

  if (/prefers-reduced-motion/.test(raw)) anyReduced = true;
  if (/(^|[;{\s])(transition|animation)(-[a-z-]+)?\s*:|@keyframes|\.animate\s*\(|requestAnimationFrame\s*\(/.test(src)) anyMotion = true;

  // PERF-CSS-001/002/004 · transiciones
  at(/(^|[;{\s])transition(-property)?\s*:\s*([^;}{]+)/g, (m, line) => {
    const isProp = !!m[2];
    for (const item of m[3].split(',').map((x) => x.trim()).filter(Boolean)) {
      const first = item.split(/\s+/)[0];
      if (first === 'all' || (!isProp && /^-?[\d.]+m?s$/.test(first))) add('PERF-CSS-002', 'warn', rel, line, `transition anima "all" (${item}); lista solo transform/opacity u otras propiedades explícitas`);
      else if (LAYOUT.test(first)) add('PERF-CSS-001', 'error', rel, line, `transition de "${first}" provoca layout en cada frame; usa transform (o FLIP)`);
      else if (PAINT.test(first)) add('PERF-CSS-004', 'warn', rel, line, `transition de "${first}" repinta en cada frame; mide su coste o anima un pseudo-elemento con opacity/transform`);
    }
  });

  // PERF-CSS-001/004 · @keyframes
  at(/@keyframes\s+([\w-]+)\s*\{/g, (m, line) => {
    const body = block(src, m.index + m[0].length - 1);
    for (const d of body.matchAll(/(?:^|[;{\s])([a-z-]+)\s*:/g)) {
      if (LAYOUT.test(d[1])) { add('PERF-CSS-001', 'error', rel, line, `@keyframes ${m[1]} anima "${d[1]}" (layout por frame); usa transform`); break; }
      if (PAINT.test(d[1])) { add('PERF-CSS-004', 'warn', rel, line, `@keyframes ${m[1]} anima "${d[1]}" (pintura por frame)`); break; }
    }
  });

  // PERF-CSS-001 · WAAPI con propiedades de layout
  at(/\.animate\s*\(/g, (m, line) => {
    const body = block(src, m.index + m[0].length - 1);
    const hit = body.match(LAYOUT_JS);
    if (hit) add('PERF-CSS-001', 'error', rel, line, `element.animate() anima "${hit[1]}" (layout por frame); usa transform`);
  });

  // PERF-CSS-003 · will-change permanente o abusivo
  const wc = [...src.matchAll(/will-change\s*:\s*([^;}]+)/g)];
  if (wc.length > 3) add('PERF-CSS-003', 'warn', rel, lineOf(src, wc[0].index), `${wc.length} declaraciones will-change en CSS; aplícalo justo antes de animar y quítalo al terminar`);
  at(/\*\s*\{[^}]*will-change/g, (m, line) => add('PERF-CSS-003', 'error', rel, line, 'will-change en el selector universal: crea capas en todos los elementos'));
  if (/\.style\.willChange\s*=\s*['"](?!auto|['"])/.test(src) && !/\.style\.willChange\s*=\s*['"](auto)?['"]/.test(src))
    add('PERF-CSS-003', 'warn', rel, lineOf(src, src.search(/\.style\.willChange/)), 'style.willChange se activa pero nunca se restablece a "auto"');

  // PERF-JS-001 · ciclo de vida y limpieza
  const count = (re) => (src.match(re) || []).length;
  const pairs = [
    [/addEventListener\s*\(/g, /removeEventListener\s*\(|\bsignal\b|AbortController/g, 'addEventListener sin removeEventListener ni AbortController/signal'],
    [/setInterval\s*\(/g, /clearInterval\s*\(/g, 'setInterval sin clearInterval'],
    [/requestAnimationFrame\s*\(/g, /cancelAnimationFrame\s*\(/g, 'requestAnimationFrame sin cancelAnimationFrame (el bucle puede quedar vivo tras destruir)'],
    [/new\s+(Resize|Intersection|Mutation|Performance)Observer\s*\(/g, /\.disconnect\s*\(|\.unobserve\s*\(/g, 'Observer sin disconnect()'],
    [/new\s+Worker\s*\(/g, /\.terminate\s*\(/g, 'Worker sin terminate()'],
    [/URL\.createObjectURL\s*\(/g, /URL\.revokeObjectURL\s*\(/g, 'createObjectURL sin revokeObjectURL'],
  ];
  for (const [open, close, msg] of pairs) {
    const n = count(open);
    if (n && !count(close)) add('PERF-JS-001', 'warn', rel, lineOf(src, src.search(open)), `${msg} (${n})`);
  }

  // PERF-JS-002 · layout thrashing: escritura de estilo y lectura de geometría en el mismo bucle
  at(/\b(for|while)\s*\(|\.(forEach|map)\s*\(/g, (m, line) => {
    let i = m.index + m[0].length - 1;
    if (m[1]) { block(src, i); const close = src.indexOf(')', i); i = src.indexOf('{', close); }
    else i = src.indexOf('{', i);
    if (i < 0 || i - m.index > 400) return;
    const body = block(src, i);
    if (STYLE_WRITE.test(body) && LAYOUT_READ.test(body)) add('PERF-JS-002', 'warn', rel, line, 'bucle que escribe estilos y lee geometría: layout síncrono forzado; lee todo primero y escribe después');
  });

  // PERF-JS-003 · animar con temporizadores
  at(/set(Interval|Timeout)\s*\([^;]*?,\s*(\d{1,2})\s*\)/g, (m, line) => {
    if (Number(m[2]) > 0 && Number(m[2]) <= 34) add('PERF-JS-003', 'warn', rel, line, `set${m[1]} con ${m[2]} ms parece animación por temporizador; usa requestAnimationFrame o CSS/WAAPI`);
  });

  // PERF-JS-004 · listeners que bloquean el scroll
  at(/addEventListener\s*\(\s*['"](touchstart|touchmove|wheel)['"]/g, (m, line) => {
    const call = block(src, src.indexOf('(', m.index));
    if (!/passive/.test(call)) add('PERF-JS-004', 'warn', rel, line, `listener de ${m[1]} sin { passive: true }: puede retrasar el scroll`);
  });

  // PERF-DOM-001 · reparseo de HTML acumulado
  at(/\.innerHTML\s*\+=/g, (m, line) => add('PERF-DOM-001', 'warn', rel, line, 'innerHTML += reparsea y recrea todo el contenido; construye un fragmento o usa insertAdjacentHTML'));

  // PERF-GFX-001 · gestión de contexto y recursos gráficos
  if (/getContext\s*\(\s*['"](webgl2?|experimental-webgl)['"]/.test(src)) {
    const line = lineOf(src, src.search(/getContext\s*\(\s*['"](webgl2?|experimental-webgl)/));
    if (!/webglcontextlost/.test(src)) add('PERF-GFX-001', 'warn', rel, line, 'contexto WebGL sin manejar webglcontextlost/webglcontextrestored');
    if (!/delete(Texture|Buffer|Framebuffer|Program|Renderbuffer)\s*\(|loseContext\s*\(/.test(src)) add('PERF-GFX-001', 'warn', rel, line, 'WebGL sin liberar recursos (deleteTexture/deleteBuffer/… o loseContext) al destruir');
  }
  if (/requestDevice\s*\(/.test(src) && !/\.lost\b/.test(src)) add('PERF-GFX-001', 'warn', rel, lineOf(src, src.search(/requestDevice\s*\(/)), 'WebGPU sin escuchar device.lost');
  if (/requestDevice\s*\(/.test(src) && !/\.destroy\s*\(/.test(src)) add('PERF-GFX-001', 'warn', rel, lineOf(src, src.search(/requestDevice\s*\(/)), 'WebGPU sin destroy() de buffers/texturas/dispositivo');

  // PERF-GFX-002 · DPR sin límite
  at(/[^\n]*devicePixelRatio[^\n]*/g, (m, line) => {
    if (!/Math\.min|clamp|maxDpr|MAX_DPR/i.test(m[0])) add('PERF-GFX-002', 'warn', rel, line, 'devicePixelRatio sin límite: con DPR 3 el área a rellenar es 9× la de DPR 1; limítalo si la nitidez extra no se percibe');
  });
}

if (anyMotion && !anyReduced) add('PERF-A11Y-001', 'error', '(conjunto)', 0, 'hay movimiento (transition/animation/animate/rAF) y ninguna regla prefers-reduced-motion en los archivos revisados');

const errors = findings.filter((f) => f.level === 'error');
if (asJson) {
  console.log(JSON.stringify({ files: files.length, ok: errors.length === 0, findings }, null, 2));
} else {
  console.log(`Pomelo · check-perf · ${files.length} archivo(s)`);
  if (!findings.length) console.log('  ✅ sin hallazgos estáticos');
  for (const f of findings) console.log(`  ${f.level === 'error' ? '❌' : '⚠️ '} ${f.id}  ${f.file}${f.line ? ':' + f.line : ''}  ${f.msg}`);
  console.log(errors.length ? `\n${errors.length} hallazgo(s) bloqueante(s).` : '\nSin bloqueantes. Esto no demuestra rendimiento: mide con frame-probe.mjs.');
}
process.exit(errors.length ? 1 : 0);
