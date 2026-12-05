# Arquitectura de componentes y selección de tecnología

## Árbol de decisión (antes de escribir código)
```
Requerimiento visual
 → ¿HTML + CSS lo resuelven (con top layer, popover, transiciones)?            → sí: HTML + CSS
 → ¿Necesita render personalizado?
     → ¿2D con cientos–pocos miles de elementos?                                → Canvas 2D (Worker/OffscreenCanvas si pesa)
     → ¿Miles+, shaders, 3D o efectos por píxel?                                → WebGL 2
     → ¿Cómputo general en GPU o pipeline moderno, con alternativa viable?      → WebGPU (+ alternativa)
 → Diseñar movimiento (animacion.md) → ciclo de vida (memoria-y-ciclo-de-vida.md)
 → Medir (presupuestos.md) → ¿cumple? no: perfilar y optimizar · sí: validar y documentar
```
**Nunca WebGL para una alerta modal.** La tecnología avanzada solo entra si un requisito la exige y se documenta en un ADR.

## Evaluación obligatoria por componente
1. Trabajo en Main Thread (init, por interacción, por frame).
2. Qué cambios producen layout, paint o solo composite.
3. Mecanismo de animación (CSS / WAAPI / rAF) y por qué.
4. Si Canvas/WebGL/WebGPU es necesario o complejidad gratuita.
5. Memoria y recursos (listeners, timers, observers, capas, texturas).
6. Comportamiento con **N instancias** simultáneas.
7. Abrir, cerrar, **interrumpir** y destruir.
8. Gama baja (CPU 4–6×, DPR alto, 60 Hz) y sin aceleración avanzada.

## Patrones por tipo
| Componente | Base recomendada | Riesgos de rendimiento |
|---|---|---|
| Dialog / modal | `<dialog>` + `showModal()` (top layer, foco, Esc, fondo inerte) | animar `backdrop-filter` grande; layout del documento al bloquear scroll |
| Popover / tooltip / menú | atributo `popover` + posicionamiento (CSS anchor positioning con `@supports`; si no, medir una vez y posicionar con `transform`) | medir en cada `scroll`; listeners globales por instancia |
| Toast | contenedor único con `role="status"` / `aria-live`; apilado con `transform`; límite de visibles | un timer por toast sin pausa; reflow del stack al entrar/salir |
| Loader / skeleton | CSS; brillo con `transform` de un pseudo-elemento, no `background-position` | shimmer que repinta toda el área; seguir animando fuera de pantalla |
| Command palette | combobox + listbox; virtualización si > ~200 opciones; filtrado troceado o en Worker | filtrar todo en cada tecla de forma síncrona |
| Motion system | motor compartido (ver `arquitectura-movimiento.md`) | un rAF por componente; estados en conflicto |

## API y librería
- Instancia = objeto con `destroy()` idempotente; sin estado global mutable salvo servicios compartidos explícitos (scheduler, toaster).
- **Delegación de eventos** en el contenedor raíz en lugar de un listener por ítem; un único listener global compartido (con contador de referencias) para `keydown`/`resize`.
- Módulos ESM sin efectos secundarios al importar (`"sideEffects": false` cuando aplique) → tree shaking.
- Carga diferida de lo pesado (`import()` de WebGL/física solo cuando se usa).
- Framework-agnóstico en el núcleo; adaptadores finos para React/Vue/Svelte que mapean montaje/desmontaje a `init/destroy`.
- TypeScript para la API pública; tests: unidad (Vitest) para lógica/física, Playwright para interacción, foco y rendimiento.
