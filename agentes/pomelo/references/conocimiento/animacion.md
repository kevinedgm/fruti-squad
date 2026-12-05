# Ingeniería de animación

Cómo ejecutar movimiento con el mínimo coste. Los **valores** (duración, curva, distancia) vienen de tokens `motion.*`; si faltan, se registra `unresolved` y va a lima.

## Elegir el mecanismo
| Caso | Mecanismo |
|---|---|
| Transición de estado declarativa (hover, abrir/cerrar) | CSS transitions / keyframes |
| Control desde JS (pausar, invertir, encadenar, `finished`) | Web Animations API (`el.animate()`) |
| Física, valores calculados por frame, Canvas | `requestAnimationFrame` con delta-time |
| Ligado al scroll | Scroll-driven animations (`animation-timeline: scroll()/view()`) con `@supports`; alternativa con IntersectionObserver |
| Transición entre vistas/estados del DOM | View Transitions API con detección; alternativa sin animación |
CSS y WAAPI sobre `transform`/`opacity` **pueden** correr en el compositor y sobrevivir a un Main Thread ocupado; rAF siempre depende del Main Thread.

## Reglas
- Anima `transform` y `opacity`; evita propiedades de geometría (ver `motor-de-render.md`). Para tamaño: escala + contraescala del contenido, o FLIP.
- **FLIP**: First (medir), Last (aplicar estado final y medir), Invert (transform al estado inicial), Play (animar a identidad). Mide una vez, anima en composición.
- Nunca `transition: all`: anima propiedades inesperadas (incluidas de layout).
- **Interrupción**: una animación nueva parte del valor actual (no salta). En WAAPI: lee el estado, `cancel()`/`commitStyles()` y arranca desde ahí; en springs, conserva la velocidad.
- **Solapamiento**: abrir mientras se cierra, varias instancias a la vez → una sola fuente de verdad por elemento (ver `arquitectura-movimiento.md`).
- Termina siempre en un estado estable y limpio: quita `will-change`, cancela rAF, resuelve promesas.

## Curvas y springs
- Easing de salida (`ease-out`) para entradas; de entrada para salidas; lineal solo para progreso/rotación continua.
- Spring: `x'' = -k(x - destino) - c·x'`. Integra con **paso fijo** (p. ej., 1/120 s, varios subpasos por frame) o solución analítica para amortiguamiento crítico; independiente de los Hz. Detén cuando `|x - destino| < ε` y `|v| < ε`: un spring sin umbral de reposo deja un rAF vivo para siempre.
- Una spring desde WAAPI: muestrea la curva a `linear()` (CSS `linear()` easing) cuando el navegador lo soporta, para ejecutarla en el compositor.

## Movimiento reducido
- `prefers-reduced-motion: reduce` → sin desplazamientos, zoom ni parallax; sustituye por fundido corto o cambio instantáneo. No basta con "más lento".
- Desde JS: `matchMedia('(prefers-reduced-motion: reduce)')` con listener de cambio.
- Movimiento automático > 5 s necesita pausa (WCAG 2.2.2).

## Frame pacing
- Frames perdidos = delta > presupuesto. Un frame de 40 ms a 60 Hz son ~2 frames perdidos: el usuario lo percibe como tirón aunque la media de FPS sea buena. Reporta p95/p99 de frame time, no solo FPS medio.
