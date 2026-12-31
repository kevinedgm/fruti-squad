# HeaderPagina

Dice dónde estás y qué puedes hacer aquí. Es la misma pieza en todos los niveles.

| Nivel | Ícono | Ruta |
|---|---|---|
| Principal | Casa, de línea | No lleva |
| Módulo | Carpeta | Principal |
| Sección | Separador | Principal › Módulo |
| Registro | Hoja | Principal › Módulo › Sección |

- **Franja:** `linear-gradient(100deg, primary-hover, franja)`, `radius-2xl`, borde inferior limpio. Sin desvanecido.
- **Ruta:** termina en el nivel de arriba. El título ya dice dónde estás; repetirlo sobra.
- **Título:** `titulo-header` en blanco, el mismo nombre que en el menú. Es el único `h1`.
- **Descripción:** opcional, una línea en `on-franja`. Si solo repite el título, no va.
- **Acciones:** una principal en `pera` con verbo y objeto («Registrar muestra») y como máximo una secundaria con contorno `franja-borde`. Las demás van en el contenido.
- El azul es sólido detrás del texto y se disuelve hacia abajo, por detrás del contenido. `--di` es el largo del difuminado: 260 px, 200 px en celular.
- Sobre el difuminado solo van tarjetas o tablas con fondo blanco, nunca texto suelto.
