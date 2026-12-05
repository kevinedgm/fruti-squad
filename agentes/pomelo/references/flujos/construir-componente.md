# Flujo · construir componente o librería

Entrada: necesidad del usuario (o un pedido), target de implementación del perfil, tokens `motion.*`. Si es una pieza de Fruti, su entrada de `.fruti/catalog.md` y su contrato mandan: pomelo no cambia su apariencia ni su comportamiento funcional.

1. **Análisis.** Comportamiento, estados, instancias simultáneas, dispositivos objetivo, restricciones (framework, bundle, navegadores). Rellena `assets/plantillas/especificacion-componente.md`.
2. **Estimación de costes.** Por estado/interacción: trabajo en Main Thread, etapas del pipeline que dispara, recursos que crea. Señala cuellos de botella probables antes de que existan.
3. **Diseño.** Árbol de `ingenieria/arquitectura-componentes.md`. Si eliges algo distinto de HTML+CSS, o una dependencia, escribe un ADR (`assets/plantillas/adr.md`) con alternativas descartadas. Para sistemas complejos, explica la arquitectura y espera conformidad antes de implementar.
4. **Implementación.** Código completo, modular, con `init/update/destroy`, interrupción, manejo de errores, accesibilidad y degradación. Valores de movimiento desde tokens.
5. **Verificación estática.** `node scripts/check-perf.mjs <archivos>`; corrige los ❌ antes de medir.
6. **Medición.** Probe (`scripts/frame-probe.mjs`) en el escenario real y en el de estrés (N instancias, interrupciones), CPU 4×, ≥ 5 ejecuciones. Prueba de fugas (`ingenieria/memoria-y-ciclo-de-vida.md`).
7. **Validación.** Resultado frente a `ingenieria/presupuestos.md`. Si no cumple: perfilar (flujo `auditar-rendimiento.md`) y volver a 4.
8. **Documentación.** `assets/plantillas/informe-rendimiento.md` + API pública + límites en `.fruti/perf/<artefacto>/`. Si el resultado obliga a cambiar una pieza de Fruti, escribe un pedido `correccion` en `.fruti/requests/<id>.md` con el informe como evidencia.
