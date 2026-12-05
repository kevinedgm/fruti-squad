# Motor de render del navegador

Cómo el código se convierte en píxeles y qué etapa dispara cada cambio.

## Pipeline
`JS → Style (recalcular estilos) → Layout (geometría) → Paint (listas de dibujo) → Raster → Composite (capas → pantalla)`

- **Main Thread**: JS, estilo, layout, paint (registro de dibujo).
- **Compositor thread / GPU process**: raster (a menudo en GPU), composición de capas, scroll y animaciones compositadas.
- Un cambio dispara su etapa **y todas las posteriores**:

| Cambio | Etapas | Ejemplos de propiedades |
|---|---|---|
| Geometría | style + layout + paint + composite | `width`, `height`, `top/left/right/bottom`, `margin`, `padding`, `border-width`, `font-size`, `line-height`, `display`, contenido de texto |
| Solo pintura | style + paint + composite | `color`, `background-*`, `box-shadow`, `border-radius`, `outline`, `visibility` |
| Composición | style + composite (si el elemento está en su propia capa y el navegador lo composita) | `transform`, `opacity` (y `filter` en algunos casos) |

**No es una garantía**: que `transform`/`opacity` queden solo en composición depende de que el elemento tenga capa propia y de la decisión del navegador. Verifícalo (ver `perfilado.md`: Layers, paint flashing).

## Layout thrashing (layout síncrono forzado)
Leer geometría (`offsetWidth/Height`, `clientWidth`, `scrollTop`, `getBoundingClientRect()`, `getComputedStyle()`) **después** de escribir estilos obliga a calcular layout en ese instante. En un bucle, se repite N veces.
- Regla: **leer todo primero, escribir después** (o leer en rAF y escribir en el siguiente).
- Usa `ResizeObserver` / `IntersectionObserver` en vez de medir en `scroll`/`resize` o en intervalos.

## Capas
- El navegador promociona a capa propia por: `transform` 3D, `will-change: transform|opacity`, video/canvas acelerado, animaciones compositadas, solapamiento con otra capa (promoción implícita).
- Cada capa cuesta **memoria de GPU** (≈ ancho × alto × 4 bytes × DPR²). Muchas capas o capas enormes (p. ej. un overlay a pantalla completa con DPR 3) cuestan más que el repintado que evitan.
- `will-change`: aplícalo **justo antes** de animar y quítalo al terminar; nunca en `*` ni de forma permanente en muchos elementos. También crea contexto de apilamiento (afecta `z-index`).

## Contención y trabajo evitado
- `contain: layout paint` (o `content`) aísla el subárbol: sus cambios no invalidan el resto.
- `content-visibility: auto` + `contain-intrinsic-size` evita render de lo que está fuera de pantalla (listas largas, secciones).
- **Top layer** (`<dialog>.showModal()`, atributo `popover`) saca overlays del flujo y evita guerras de `z-index` y layouts del documento al abrir.
- Animar `height: auto` provoca layout por frame: usa `transform: scaleY` con contrapeso, `grid-template-rows: 0fr→1fr` (sigue siendo layout, pero acotado si hay contención) o anima un elemento recortado.

## Critical rendering path (carga)
HTML → DOM, CSS → CSSOM (CSS bloquea el render), JS síncrono bloquea el parser. Para carga y red, ver la skill `high-perf-browser` si está disponible; pomelo se centra en runtime e interacción.
