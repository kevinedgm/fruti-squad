# Canvas 2D, WebGL y WebGPU

## Elegir
| Necesidad | Tecnología |
|---|---|
| Dibujo 2D personalizado, cientos–pocos miles de elementos | Canvas 2D |
| Miles+ de elementos, shaders, 3D, efectos por píxel | WebGL 2 (GLSL ES 3.0) |
| Cómputo general en GPU, pipelines modernos, compute shaders | WebGPU (WGSL), con alternativa |
Detecta siempre: `canvas.getContext('webgl2')` puede devolver `null`; `navigator.gpu` puede no existir o `requestAdapter()` devolver `null`. La interfaz debe funcionar sin ellos (degradación).

## Canvas 2D
- Escala el backing store por DPR (limitado) y dibuja en coordenadas CSS con `ctx.scale`.
- Redibuja solo lo que cambia (dirty rects) o usa capas de canvas separadas para fondo estático y primer plano.
- `OffscreenCanvas` + Worker (`canvas.transferControlToOffscreen()`) saca el dibujo del Main Thread.
- `ImageBitmap` (`createImageBitmap`) decodifica fuera del hilo principal.

## WebGL
- Recursos: buffers (vértices/índices), texturas, framebuffers, programas. **Todo lo creado se libera** (`deleteBuffer`, `deleteTexture`, `deleteFramebuffer`, `deleteProgram`) en el destroy.
- **Pérdida de contexto**: escucha `webglcontextlost` (llama `preventDefault()` para poder restaurar) y `webglcontextrestored` (recrea recursos). El navegador limita los contextos activos (en Chromium, del orden de 16) y pierde los más antiguos: una librería que crea un contexto por instancia acabará perdiéndolos → comparte un contexto o usa un canvas compartido.
- `WEBGL_lose_context.loseContext()` libera el contexto de forma explícita al destruir.
- Instancing nativo en WebGL 2 (`drawArraysInstanced`); VAOs para reducir llamadas de estado.
- No leas de vuelta (`readPixels`, `getError` en bucle) en el camino caliente: sincroniza CPU y GPU.

## WebGPU
- `adapter → device → queue`; pipelines de render y de cómputo con WGSL; bind groups para recursos.
- Escucha `device.lost` y recrea; `buffer.destroy()`, `texture.destroy()`, `device.destroy()` al terminar.
- Compute shaders para simulaciones/partículas/procesado de imagen cuando el volumen lo justifica.
- Soporte desigual entre navegadores y plataformas: feature-detect y alternativa (WebGL 2 o Canvas 2D) obligatoria.

## Integración con la UI
- El canvas es opaco para lectores de pantalla: la información esencial vive también en el DOM (texto, `aria-*`, tabla alternativa).
- Pausa el bucle de render cuando el canvas no es visible (`IntersectionObserver`, `document.visibilityState`).
- Respeta `prefers-reduced-motion`: render estático o transiciones mínimas.
