# Memoria y ciclo de vida

Todo componente pasa por **init → update → interrupt → destroy** y destroy deja el sistema como estaba.

## Inventario de recursos (decláralo en la especificación)
| Recurso | Liberación |
|---|---|
| Listeners | `AbortController` por instancia: `addEventListener(t, fn, { signal })` y `controller.abort()` en destroy |
| Timers / intervalos | guardar ids; `clearTimeout` / `clearInterval` |
| rAF | guardar id; `cancelAnimationFrame`; no reprogramar tras destroy |
| Observers (Resize/Intersection/Mutation) | `disconnect()` |
| Animaciones WAAPI | `cancel()` o terminar con `commitStyles()` y `cancel()` |
| Workers | `terminate()`; rechazar mensajes pendientes |
| URLs de objeto | `URL.revokeObjectURL` |
| Canvas / WebGL / WebGPU | ver `conocimiento/webgl-webgpu.md`: borrar recursos, `loseContext`, `destroy()` |
| Nodos DOM | eliminar del documento y soltar referencias JS (evitar nodos separados retenidos) |
| Suscripciones a servicios compartidos | desuscribir; el servicio libera su listener global cuando el contador llega a 0 |

## Reglas
- `destroy()` **idempotente** y seguro en mitad de una animación o petición.
- Comprobar `destroyed` en callbacks asíncronos (promesas, timers, `finished`) antes de tocar el DOM.
- Sin asignaciones por frame en el camino caliente (pools, typed arrays, objetos reutilizados).
- Cachés con límite y expiración.

## Prueba de fugas (obligatoria para librerías)
1. Heap snapshot base.
2. Crear y destruir el componente N veces (p. ej., 50), forzar GC (DevTools).
3. Snapshot final: heap y nº de nodos/listeners deben volver a la base (tolerancia pequeña y estable). Buscar "Detached" en el snapshot.
4. Performance monitor: listeners y nodos DOM no crecen con los ciclos.
