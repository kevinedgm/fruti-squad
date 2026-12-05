# GPU y gráficos

Cargar solo si el componente dibuja con Canvas/WebGL/WebGPU o si hay sospecha de coste en GPU (capas, texturas, fill rate).

## CPU vs GPU
- CPU: pocos núcleos, lógica con ramas, latencia baja. GPU: miles de hilos simples, el mismo programa sobre muchos datos (vértices, píxeles).
- La GPU gana cuando hay **mucho paralelismo uniforme** (miles de partículas, transformaciones por píxel). Pierde cuando hay que subir datos cada frame, muchas llamadas pequeñas o lógica con ramas.
- El cuello suele estar en la **frontera**: subir texturas/buffers (CPU→GPU) y leer resultados (GPU→CPU, `readPixels` bloquea).

## Pipeline gráfico
1. **Vértices**: el vertex shader transforma posiciones.
2. **Rasterización**: triángulos → fragmentos (candidatos a píxel).
3. **Fragmentos**: el fragment shader calcula el color de cada uno. Coste ∝ píxeles cubiertos × complejidad del shader × capas solapadas (**overdraw**).
4. Mezcla y escritura al framebuffer.

## Memoria (VRAM)
- Textura RGBA8 = ancho × alto × 4 bytes. 4096×4096 ≈ **64 MiB**; con mipmaps ≈ ×1.33. Un canvas a pantalla completa en un móvil con DPR 3 es una textura grande que se rellena cada frame.
- Limita el DPR efectivo (p. ej., `Math.min(devicePixelRatio, 2)`) cuando la nitidez extra no se percibe.
- Ancho de banda: fill rate y lecturas de textura dominan en móviles; reduce resolución de pases intermedios (blur a 1/2 o 1/4).

## Llamadas de dibujo
- Cada draw call tiene coste de CPU (validación, cambio de estado). Muchos objetos → **batching** (un buffer con todo) o **instancing** (una geometría, N instancias).
- Evita cambios de estado/programa entre llamadas; ordena por material.

## Cuándo NO usar GPU explícita
- UI estándar (modales, toasts, menús, formularios): HTML + CSS. El compositor ya usa la GPU para composición.
- Gráficos de datos con < unos miles de elementos: SVG o Canvas 2D suelen bastar.
- Efectos que CSS resuelve (`filter`, `backdrop-filter`, gradientes): CSS primero, midiendo coste de paint.
