# Flujo · laboratorio de rendimiento (benchmark de librería)

Compara una **versión de referencia** con una **versión optimizada** bajo el mismo escenario.

## Escenarios estándar
| Escenario | Qué mide |
|---|---|
| 100 overlays animándose a la vez | frame time p95, frames perdidos, long tasks |
| Abrir/cerrar 50 veces | heap, nodos, listeners tras GC (fugas) |
| Interrupción rápida (abrir-cerrar-abrir) | continuidad, errores, rAF vivos |
| Lista/command palette con 10.000 ítems, escribir 10 teclas | INP por tecla, long tasks |
| Gama baja: CPU 6×, DPR 3 | degradación correcta, presupuesto |

## Método
1. Página de laboratorio aislada (sin el resto de la app) con un botón por escenario y el probe (`scripts/frame-probe.mjs`) cargado.
2. Playwright: viewport y DPR fijos, `Emulation.setCPUThrottlingRate` vía CDP, 1 ejecución de calentamiento, ≥ 5 medidas por versión, orden alternado A/B/A/B para repartir el ruido.
3. Resultado por escenario: mediana y p95 de cada métrica, para ambas versiones, y la diferencia. Una mejora menor que la variación entre ejecuciones **no es una mejora**.
4. Guardar los JSON crudos en `.fruti/perf/<artefacto>/` y el resumen en el informe.
5. Para regresión en CI: el mismo script con umbral (ver `conocimiento/perfilado.md`).

## Esqueleto Playwright
```js
const cdp = await page.context().newCDPSession(page);
await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });
await page.goto(labUrl);
const report = await page.evaluate(async () => {
  const { createProbe } = await import('/frame-probe.mjs');
  const probe = createProbe({ budgetMs: 1000 / 60 });
  probe.start();
  await window.runScenario('overlays-100');   // definido en la página de laboratorio
  return probe.stop();
});
```
