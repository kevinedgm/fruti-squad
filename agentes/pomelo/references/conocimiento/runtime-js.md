# Runtime de JavaScript y Main Thread

Cargar cuando el coste está en ejecución de JS, planificación del trabajo o memoria.

## Event loop (modelo de trabajo)
1. Se ejecuta **una tarea** (macrotask): script, evento, `setTimeout`, `MessageChannel`, I/O.
2. Se vacía **toda** la cola de microtareas (`Promise.then`, `queueMicrotask`, `MutationObserver`). Una cadena de microtareas que se realimenta bloquea el render igual que un bucle.
3. **Oportunidad de render** (si toca frame): callbacks de `requestAnimationFrame` → estilo → layout → paint → composite.
4. Si sobra tiempo antes del siguiente frame, el navegador puede llamar a `requestIdleCallback`.

Consecuencia: mientras corre JS en el Main Thread, no hay input, ni estilo, ni layout, ni paint para esa pestaña. Las animaciones que dependen del Main Thread se congelan; las que corren en el compositor (ver `motor-de-render.md`) pueden seguir.

## Long tasks
- Tarea > **50 ms** = long task (Long Tasks API, `PerformanceObserver` con `type: 'longtask'`). En Chromium, `long-animation-frame` (LoAF) da atribución por script.
- Trocear: dividir trabajo en bloques y ceder el hilo entre ellos (`scheduler.yield()` / `scheduler.postTask()` donde existan; `setTimeout(0)`/`MessageChannel` como alternativa). La disponibilidad de `scheduler.*` y de `requestIdleCallback` **varía por navegador**: detecta la función y prevé alternativa.
- Lo que no necesita el DOM → **Web Worker**. Mover datos tiene coste: `postMessage` copia (structured clone) salvo **transferibles** (`ArrayBuffer`, `ImageBitmap`, `OffscreenCanvas`), que se transfieren sin copia.
- `SharedArrayBuffer` exige aislamiento cross-origin (`COOP: same-origin` + `COEP: require-corp`); no lo propongas sin confirmar que el despliegue lo admite.

## requestAnimationFrame
- Corre justo antes del paint, a la frecuencia de la pantalla (60/120/144 Hz); se **pausa en pestañas ocultas**.
- Anima con el **timestamp** que recibe (delta-time), nunca contando frames: a 120 Hz un "frame" dura la mitad.
- Un bucle rAF que no se cancela al terminar o al destruir el componente es una fuga de CPU y de batería. Detén el bucle cuando no haya nada que animar.
- `setTimeout(fn, 16)` para animar desincroniza con el refresco y produce tirones: no.

## Memoria y recolección de basura (GC)
- Asignar objetos/closures/arrays **por frame** genera basura → pausas de GC en mitad de una animación. En bucles calientes: reutiliza objetos, usa typed arrays, evita `map/filter` que crean arrays en cada frame.
- Fugas típicas: listeners globales sin quitar, timers/intervalos vivos, observers sin `disconnect()`, closures que retienen nodos, **nodos DOM separados** (detached) referenciados desde JS, cachés sin límite.
- Herramientas: heap snapshots (comparar antes/después de abrir-cerrar N veces), Allocation timeline, panel Memory. `performance.memory` es solo Chromium y no estándar; `performance.measureUserAgentSpecificMemory()` exige aislamiento cross-origin.

## Señales de diagnóstico
| Síntoma | Sospecha |
|---|---|
| Barras amarillas largas en el Main | JS síncrono, long task |
| Dientes de sierra en el heap + pausas | asignación por frame / GC |
| Heap que crece tras abrir/cerrar | fuga en ciclo de vida |
| Input tardío (INP alto) con poco render | handler pesado o cola de microtareas |
