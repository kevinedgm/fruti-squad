# Presupuestos de rendimiento

Valores de referencia en `.fruti/runtime/pomelo.yaml` → `budgets`; el perfil del proyecto (`performance.*`) los sobrescribe. **No son garantías universales**: dependen de Hz, dispositivo, navegador y complejidad de la app. Cada informe dice contra qué presupuesto se midió.

## Frame
| Pantalla | Frame total | Trabajo propio recomendado |
|---|---|---|
| 60 Hz | 16,67 ms | ≈ 10 ms (el navegador necesita el resto para estilo, layout, paint, composite) |
| 120 Hz | 8,33 ms | proporcionalmente menor |
| 144 Hz | 6,94 ms | proporcionalmente menor |
- Frames perdidos en la animación medida: ≤ 1 % con CPU 4×. Reporta p95/p99 de frame time.

## Main Thread e interacción
- Sin long tasks > 50 ms durante animaciones e interacciones del componente.
- INP ≤ 200 ms (bueno); objetivo del componente: respuesta visual en el siguiente frame.
- CLS del componente: 0 (los overlays no desplazan contenido).

## Memoria y GPU
- Tras N ciclos crear/destruir, heap, nodos DOM y listeners vuelven a la base.
- Capas: sin promoción permanente innecesaria; estimar VRAM de capas y texturas grandes (ancho × alto × 4 × DPR²) y justificarla.
- Bundle: declarar coste del componente (min+gzip) y que lo pesado se carga bajo demanda.

## Cómo se declara un resultado
`medido` (con entorno, ejecuciones, mediana y p95) · `estimado` (razonamiento, sin medición) · `no verificado`. Solo `medido` cuenta como cumplimiento.
