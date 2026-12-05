# Perfilado y medición

Ninguna optimización vale sin medición reproducible frente a una línea base.

## Entorno controlado (decláralo siempre en el informe)
- Navegador y versión, SO, dispositivo, frecuencia de pantalla (Hz), DPR, tamaño de viewport.
- **CPU throttling** 4× (o 6× para gama baja) en DevTools o vía CDP (`Emulation.setCPUThrottlingRate`).
- Perfil limpio (sin extensiones), pestaña en primer plano, build de producción.
- Calentamiento (1 ejecución descartada) y **≥ 5 ejecuciones**; reporta **mediana y p95**, no la mejor.

## Chrome DevTools
- **Performance**: pista Main (tareas, long tasks marcadas en rojo), Frames (frames perdidos/parciales), Compositor y GPU, Layout Shifts. Graba la interacción concreta, no una sesión larga.
- **Rendering**: Paint flashing (qué se repinta), Layer borders, Layout Shift Regions, Frame rendering stats.
- **Layers**: capas, motivo de composición y memoria estimada.
- **Performance monitor**: CPU, heap JS, nodos DOM, listeners, recálculos de estilo/layout por segundo en vivo.
- **Memory**: heap snapshots (comparar tras abrir/cerrar N veces), allocation timeline, nodos separados (detached).

## APIs de medición
- `performance.mark()` / `performance.measure()` alrededor del trabajo propio.
- `PerformanceObserver`: `longtask`, `long-animation-frame` (Chromium), `event` (latencia de interacción → INP), `layout-shift`, `largest-contentful-paint`.
- Frame time: deltas de rAF (`scripts/frame-probe.mjs` los recoge y resume).
- Web Vitals de campo: INP ≤ 200 ms, LCP ≤ 2,5 s, CLS ≤ 0,1 (umbral "bueno", percentil 75).

## Automatizado (regresión)
- Playwright + CDP: throttling, `page.addInitScript` para inyectar el probe, `page.evaluate` para leer el informe; `Tracing.start/stop` si se necesita la traza.
- Lighthouse/CI para carga; para interacción y animación, escenarios propios con el probe.
- Umbral de regresión: falla si la mediana empeora más que la variación observada entre ejecuciones (p. ej., > 10 % y fuera del rango p95 de la base).

## Interpretación
| Ves | Significa |
|---|---|
| Tareas "Recalculate Style" grandes | selectores costosos o invalidación amplia |
| "Layout" repetido dentro de una tarea | layout thrashing |
| Paint grande en cada frame | se anima una propiedad de pintura o falta capa |
| Frames perdidos con Main libre | coste de raster/composición o GPU (capas grandes, blur, DPR) |
| Heap creciente | fuga (ver `runtime-js.md`) |
