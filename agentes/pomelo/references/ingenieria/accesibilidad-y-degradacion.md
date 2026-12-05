# Accesibilidad y degradación progresiva

El rendimiento no justifica perder accesibilidad; la sofisticación gráfica no justifica que algo deje de funcionar.

## Accesibilidad (no negociable)
- HTML semántico primero; ARIA solo para lo que el HTML no expresa.
- Foco: al abrir un overlay, el foco entra y queda contenido (el `<dialog>` modal lo resuelve); al cerrar, vuelve al disparador. Esc cierra.
- Anuncios: toasts y estados de carga con regiones vivas (`role="status"` / `aria-live="polite"`; `alert` solo para lo urgente). Toasts con tiempo: pausar en hover/foco y tiempo suficiente (WCAG 2.2.1).
- `prefers-reduced-motion`: política explícita (ver `conocimiento/animacion.md`). Movimiento > 5 s con control de pausa (2.2.2). Nada que destelle > 3 veces/s (2.3.1).
- Canvas/WebGL: equivalente textual o en DOM de la información esencial; controles operables por teclado fuera del canvas.
- Virtualización: mantener `aria-setsize`/`aria-posinset` y el foco en ítems que se reciclan.

## Degradación progresiva
- Sin WebGPU → WebGL 2 → Canvas 2D → contenido estático: la función se conserva aunque baje el efecto.
- APIs nuevas (View Transitions, scroll-driven, anchor positioning, `scheduler.yield`) siempre tras detección (`@supports`, `'x' in obj`) con alternativa que funciona.
- Gama baja / ahorro de batería: reducir DPR, partículas, blur; pausar lo no visible (`visibilitychange`, IntersectionObserver).
- Sin JS (cuando el proyecto lo exija): el contenido y las acciones básicas siguen disponibles.
