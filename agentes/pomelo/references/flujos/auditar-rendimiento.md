# Flujo · auditar rendimiento (código lento)

**No reescribas antes de diagnosticar.** El primer entregable es dónde está el coste, con evidencia.

1. **Reproducir.** Escenario concreto (qué interacción, cuántos datos, qué dispositivo). Sin reproducción no hay diagnóstico.
2. **Línea base.** Medir con entorno declarado (`conocimiento/perfilado.md`): frame time p50/p95, long tasks, INP de la interacción, heap.
3. **Estático.** `node scripts/check-perf.mjs` sobre los archivos implicados: pistas, no veredicto.
4. **Localizar** en la traza a qué categoría pertenece el coste dominante:
   - JavaScript y ejecución síncrona
   - Recalcular estilos / layout (y thrashing)
   - Paint y rasterización
   - Composición (capas, overdraw)
   - Transferencias a GPU / texturas / DPR
   - Gestión de eventos (handlers pesados, listeners duplicados)
   - Garbage collection / fugas
5. **Hipótesis y cambio mínimo.** Una causa, un cambio, una medición. No mezclar varias optimizaciones en un solo paso: no sabrás cuál funcionó.
6. **Medir de nuevo** con el mismo entorno; comparar mediana y p95 con la base y su variación.
7. **Informe** con la plantilla: causa raíz, evidencia (captura/traza/números), cambio, resultado, lo no verificado.
