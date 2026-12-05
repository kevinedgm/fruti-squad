# Arquitectura de movimiento compartida (motion engine)

Para librerías con muchos componentes animados: un motor central en lugar de un mecanismo por componente.

```
Motion Engine
├── Scheduler          un solo bucle rAF para todo el JS-driven motion; se detiene sin trabajo
├── Frame controller   delta-time, presupuesto por frame, fases read → compute → write
├── Easings / springs  funciones puras; springs con paso fijo y umbral de reposo
├── Token adapter      lee motion.* (duraciones, curvas) de los tokens; no hay valores propios
├── Reduced motion     una suscripción a prefers-reduced-motion; políticas por tipo de movimiento
└── Lifecycle manager  registro por elemento; interrupción, cancelación y limpieza
UI: Dialog · Modal · Toast · Tooltip · Popover · Overlay → piden movimiento al motor
```

## Contratos
- **Una fuente de verdad por elemento**: el motor guarda la animación activa por elemento/propiedad; una nueva solicitud interrumpe la anterior desde el valor y la velocidad actuales.
- **Delegar al compositor cuando se pueda**: si el movimiento es `transform`/`opacity` con curva expresable (incluida `linear()` muestreada), el motor usa WAAPI y no ocupa el bucle rAF.
- **Fases por frame**: todas las lecturas de geometría primero, luego cálculo, luego escrituras. Nunca intercalar.
- **Presupuesto**: si el trabajo JS del frame supera el presupuesto (ver `presupuestos.md`), degradar: saltar a estado final las animaciones no esenciales antes que perder frames en las esenciales.
- **API**: `animate(el, to, opts) → handle` con `finished` (promesa), `cancel()`, `reverse()`; `opts` referencia tokens (`duration: 'motion.duration.short'`), no milisegundos sueltos.
- **Reducido**: el motor aplica la política (`fade` | `instant`) sin que cada componente lo reimplemente.
- **Limpieza**: al terminar o destruir, quitar `will-change`, resolver/rechazar promesas, liberar referencias; con 0 animaciones activas el bucle rAF no existe.

## Pruebas mínimas
- 100 overlays abriéndose a la vez: frame time p95 dentro de presupuesto con CPU 4×.
- Abrir/cerrar/abrir rápido: sin saltos (continuidad de valor y velocidad).
- Destruir en mitad de la animación: sin errores, sin rAF vivo, heap estable.
