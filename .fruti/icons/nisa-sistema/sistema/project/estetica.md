# Estética de Nisa Nabani

Aprobada el 31 de diciembre de 2026. Sirve para repetir el mismo aspecto en el sistema real. Todos los valores están en `nisa.css`; este documento dice cuáles son y por qué.

## En una frase

Fondo gris azulado, tarjetas blancas con esquinas amplias y sombra casi invisible, un header azul marino que se difumina detrás del contenido, y lima solo donde está la acción principal.

## Las siete reglas que hacen el estilo

1. **El color fuerte vive arriba.** El azul ocupa el header de la página y el de las ventanas. Lo demás es blanco sobre gris claro.
2. **El lima se usa una vez.** Es el botón principal del header. También aparece dentro de los íconos y en el módulo abierto del menú.
3. **La esquina crece con el tamaño.** 12 en botones y campos, 18 en tarjetas, 24 en menú, header y ventanas.
4. **La sombra es azul, no negra.** Entre más flota la pieza, más grande y más difusa.
5. **Dos letras, dos trabajos.** Poppins para leer; Google Sans Code para lo que se mide, se compara o se copia.
6. **Nada de texto baja de 14 px** y nada va en mayúsculas sostenidas.
7. **Un estado siempre lleva ícono y palabra.** El color solo acompaña.

## Cómo aplicarla

1. Cargar las letras y el archivo:

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Google+Sans+Code:wght@400;500;600&family=Poppins:wght@400;500;600&display=swap">
<link rel="stylesheet" href="/css/nisa.css">
```

2. Poner `class="nisa"` en el contenedor de **una sola pantalla**. Los valores y las clases `nn-` solo funcionan ahí dentro, así que el resto del sistema no cambia.
3. Compararla con `ejemplo.html`. Si coincide, pasar la clase a `<body>` y seguir pantalla por pantalla.
4. Cargar `nisa.js` si se usan el menú de celular y la barra fija.

Si los estilos actuales pisan a los nuevos, cargar `nisa.css` al final.

## Header que se difumina

Es la pieza que más identifica al sistema.

- Degradado de izquierda a derecha: `linear-gradient(100deg, #021C52, #0A3690)`.
- El azul es sólido detrás de la ruta, el título y los botones. Desde el borde inferior del header baja 260 px más, 200 px en pantallas de 900 px o menos, hasta volverse transparente.
- No baja de forma pareja: conserva 95, 80, 50, 20 y 5 % de opacidad al 10, 24, 45, 68 y 86 % del recorrido. Con una caída recta se nota una raya donde empieza.
- Se hace con `mask` en un `::before` detrás del contenido, no con una imagen.
- Encima de la parte difuminada solo van piezas con fondo blanco, nunca texto suelto.
- Esquinas de 24 px arriba; ninguna en celular, donde llega a los bordes.

## Marco de la página

- Margen exterior de 16 px y 16 px entre menú y contenido. Menú de 308 px; plegado, 84.
- El texto del header y las tarjetas empiezan en la misma línea: 32 px, 16 en celular.
- 16 px entre tarjetas. Relleno de tarjeta: 20 arriba, 24 a los lados, 22 abajo.
- Al bajar, el header se reduce a una barra fija de 60 px con ícono de 44 y título de 18.

## Botones

| Tipo | Fondo | Texto | Borde | Al pasar |
|---|---|---|---|---|
| Principal | `#052A76` | blanco | igual al fondo | `#021C52` |
| Secundario | blanco | `#052A76` | 1 px `#858DA3` | `#E8EDF7` |
| Irreversible | `#B42318` | blanco | igual al fondo | `#8F1A11` |
| Principal en header | `#C2D225` | `#141B33` | ninguno | `#D0E03A` |
| Secundario en header | transparente | blanco | 1.5 px `#9DB2EA` | blanco al 12 % |

- 44 px de alto; 48 en el header y junto a un campo. Esquina de 12. Relleno 8 × 18; en el header 10 × 20.
- Al presionar se encogen a 0.98. No llevan sombra ni degradado.

## Campos

- 48 px de alto, esquina de 12, relleno 10 × 14, borde de 1 px `#858DA3`.
- Nombre arriba, a 6 px, en 15/20 peso 500. La unidad va dentro, a la derecha.
- **Foco:** contorno de 3 px `#052A76`. **Error:** borde de 2 px `#B42318` y mensaje en `#8F1A11`.
- **Dato calculado o traído de otra parte:** fondo `#E8EDF7`, texto azul y sin borde. Se ve que no se escribe.

## Etiquetas de estado

Píldora de 26 px de alto, texto de 14 peso 500, ícono de 16 y relleno 3 × 12 × 3 × 8.

| Clase | Fondo | Texto | Ejemplo |
|---|---|---|---|
| (sin clase) | `#E8EDF7` | `#052A76` | Por revisar |
| `conforme` | `#E3F1E4` | `#1E5A22` | Aprobada |
| `alerta` | `#FBF0CC` | `#6B4B00` | Regresada |
| `fuera` | `#FDE7E5` | `#8F1A11` | Cancelada |
| `vacio` | sin fondo, contorno `#858DA3` | `#141B33` | Sin capturar |

El estatus de la muestra tiene sus seis colores propios: ver `EstatusMuestra`.

## Ventanas

- Hasta 880 px de ancho, esquina de 24. Detrás, velo `rgba(2,20,60,.5)` con desenfoque de 3 px.
- **Header** con tres cosas: placa blanca de 64 px con ícono de 50, título y folio. Mínimo 136 px de alto, relleno 32 × 68 × 28 × 32. Mismo degradado azul de las páginas; por detrás del contenido baja 180 px hasta volverse transparente.
- **Rojo** `#5E0F09` a `#9C2017` solo si en la ventana se captura algo y la acción no se puede deshacer. Para solo confirmar se usa un diálogo de mensaje.
- **Folio** en blanco, letra de código 17/26, debajo del título y sin caja.
- **Contenido** en una hoja blanca con esquina de 18 y relleno de 28, sobre el fondo `#F2F4F8`. El código del formato va al final, en gris.
- **Pie** sin línea ni fondo; botones a la derecha y el principal al final.
- **Estructura:**

```html
<dialog class="nn-ventana" aria-labelledby="t">
  <div class="nn-vh"> <!-- + «peligro» si no se puede deshacer -->
    <span class="nn-placa"><img src="icono.svg" alt=""></span>
    <div><h2 id="t">Título</h2><div class="nn-linea"><b>Folio</b></div></div>
    <button class="nn-ib" data-nn-cierra aria-label="Cerrar">…</button>
  </div>
  <div class="nn-vc"><div class="nn-hoja">Contenido <p class="nn-doc">Código del formato</p></div></div>
  <div class="nn-vp">Botones</div>
</dialog>
```

- **Al desplazar** el header baja a 72 px: placa de 44, título de 18 en un renglón y el folio. Lo hace `nisa.js`.
- **Si la ventana mide menos de 600 px de ancho:** mínimo 116 px, placa de 56, título 22/28, hoja con relleno 24 × 20.
- **A 700 px o menos** sube desde abajo, a todo el ancho, con esquinas solo arriba.

## Diálogos de mensaje

Aprobados el 2 de enero de 2027. Son para decidir algo o enterarse antes de seguir; no llevan campos ni header.

- 400 px de ancho, esquina de 20, relleno de 24 (22 × 18 en celular). Siempre al centro, también en celular.
- Señal de 64 px, título 20/27 peso 600, texto 15/23, todo centrado. El tono de fondo se desvanece a blanco en 128 px.
- Botones en una fila: salida a la izquierda, acción principal a la derecha. Si no caben, se apilan.
- Cada señal tiene silueta propia, para que no dependa del color.

| Uso | Clase | Señal | Botón principal |
|---|---|---|---|
| Éxito | `exito` | `exito.svg` | azul |
| Confirmación | (sin clase) | `confirmacion.svg` | azul |
| Advertencia | `alerta` | `advertencia.svg` | azul |
| Error | `error` | `error.svg` | azul |
| Acción irreversible | `error` | `irreversible.svg` | rojo |
| Información | (sin clase) | `informacion.svg` | azul |
| Sesión por cerrarse | (sin clase) | `sesion.svg` | azul |

```html
<dialog class="nn-mensaje error" role="alertdialog" aria-labelledby="t" aria-describedby="d">
  <svg>…</svg> <!-- señal, en línea para que el trazo se anime -->
  <h2 id="t">¿Cancelar la muestra?</h2>
  <div id="d"><p class="nn-clave">No se puede deshacer.</p><p><b>EJ-0116</b> pasará a Cancelada y dejará de procesarse.</p></div>
  <div class="nn-mp"><button class="nn-b" autofocus>Conservar</button><button class="nn-b peligro">Cancelar muestra</button></div>
</dialog>
```

- **Foco al abrir:** en la acción principal; si no se puede deshacer, en la salida.
- **Esc** equivale a la salida, nunca a la acción. Si Esc cierra la sesión o continúa con datos incompletos, está mal.

## Tablas y listas

- Dentro de una tarjeta, con una línea de 1 px entre renglones. Sin franjas de color ni líneas verticales.
- Celda de 15 × 20. Encabezado en `#535B70` peso 600.
- Resultados en código, 16 peso 600, azul, alineados a la derecha. La unidad al lado, en 14 y gris.

## Movimiento

- Lo que entra frena suave: `cubic-bezier(.2,.8,.2,1)`. Nada rebota.
- Con «reducir movimiento» activado en el equipo, todo queda quieto.

## Íconos

- **De línea** en menú y botones: trazo de 2, puntas redondas, del color del texto.
- **A color** en header, portadas y ventanas: azul `#052A76`, blanco y lima. No se cambian de color.
- La placa blanca del header mide 80 px y el ícono dentro, 64.

## Qué no hacer

- Negro puro en texto o sombras: el texto es `#141B33`.
- Lima como texto sobre blanco: no se lee.
- Una tarjeta dentro de otra tarjeta. Para agrupar por dentro se usa el panel `#E8EDF7`.
- Bordes de color en un lado de la tarjeta, degradados en botones o más de un botón principal.
- Un diálogo para un resultado común, como «Cambios guardados»: eso va en el aviso pequeño.

## Todos los valores

### Colores

| Variable | Valor | Uso |
|---|---|---|
| `--nn-bg` | `#F2F4F8` | Fondo de la página. Gris azulado muy claro: hace que las tarjetas blancas se noten sin bordes fuertes. |
| `--nn-surface` | `#FFFFFF` | Tarjetas, tablas, paneles y campos. También el texto y los íconos sobre «primary» (blanco, 13.1:1). |
| `--nn-text` | `#141B33` | Texto principal. 17.0:1 sobre «bg». |
| `--nn-text-muted` | `#535B70` | Datos secundarios, encabezados de columna, unidades y ayudas. 6.8:1 sobre blanco. |
| `--nn-border` | `#DFE3EC` | Línea de 1 px alrededor de tarjetas y entre renglones. Decorativa. |
| `--nn-border-control` | `#858DA3` | Borde de campos y botones secundarios: 3.3:1 sobre blanco. |
| `--nn-primary` | `#052A76` | Azul de Nisa Nabani. Acción principal sobre fondo claro, enlaces, módulo activo del menú y cuerpo de los íconos. Blanco encima: 13.1:1. |
| `--nn-primary-hover` | `#021C52` | Azul al pasar el cursor e inicio de la franja del header. |
| `--nn-primary-soft` | `#E8EDF7` | Sección activa del menú, fila seleccionada e iniciales de usuario. «primary» encima: 11.2:1. |
| `--nn-pera` | `#C2D225` | Acento lima. En la franja, la única acción principal; en los íconos, un detalle. Texto «text» encima: 10.2:1. Nunca como texto sobre blanco ni como fondo repetido. |
| `--nn-conforme` | `#2E7D32` | Dentro del límite: barras, puntos y palomitas. 5.1:1 sobre blanco. |
| `--nn-conforme-soft` | `#E3F1E4` | Fondo de la etiqueta «Aprobada». |
| `--nn-on-conforme-soft` | `#1E5A22` | Texto sobre «conforme-soft»: 7.1:1. Necesario porque «conforme» encima mide 4.4:1. |
| `--nn-fuera` | `#B42318` | Fuera del límite, borde de campo con error y botón de acción irreversible. 6.6:1 sobre blanco. |
| `--nn-fuera-soft` | `#FDE7E5` | Fondo de la etiqueta de rechazo o cancelación. |
| `--nn-alerta` | `#8A6100` | Marcadores e íconos de alerta. 5.5:1 sobre blanco. |
| `--nn-alerta-soft` | `#FBF0CC` | Fondo de la etiqueta «Regresada» y de los avisos. |
| `--nn-franja` | `#0A3690` | Final del degradado de la franja: linear-gradient(100deg, primary-hover, franja). Blanco encima: 10.8:1. |
| `--nn-on-franja` | `#DCE5FA` | Ruta y descripción sobre la franja. 8.6:1 en el punto más claro. |
| `--nn-franja-borde` | `#9DB2EA` | Contorno del botón secundario y flechas de la ruta sobre la franja. 5.1:1. |
| `--nn-icono-menu` | `#4A5B8C` | Íconos de línea inactivos del menú. 6.6:1 sobre blanco. |
| `--nn-icono-pestana` | `#6F8FD6` | Pestaña de los íconos de carpeta, separador y hoja. Solo dentro del ícono. |
| `--nn-surface-soft` | `#F8FAFD` | Tira de firmas y renglón al pasar el cursor. |
| `--nn-menu-texto` | `#333C58` | Texto de las opciones del menú en reposo. |
| `--nn-menu-hover` | `#F1F4FB` | Opción del menú al pasar el cursor. |
| `--nn-franja-subrayado` | `#8FA6E3` | Subrayado de los enlaces de la ruta. |
| `--nn-pera-hover` | `#D0E03A` | Botón lima del header al pasar el cursor. |
| `--nn-on-alerta-soft` | `#6B4B00` | Texto de etiqueta sobre «alerta-soft». |
| `--nn-aviso-texto` | `#4A3400` | Texto corrido sobre «alerta-soft». |
| `--nn-fuera-texto` | `#8F1A11` | Mensajes de error y texto sobre «fuera-soft». |
| `--nn-fuera-hover` | `#8F1A11` | Botón rojo al pasar el cursor. |
| `--nn-peligro-inicio` | `#5E0F09` | Inicio del degradado rojo del header de ventana. Solo si la acción no se puede deshacer. |
| `--nn-peligro-franja` | `#9C2017` | Final de ese degradado. Blanco encima: 8.0:1. |
| `--nn-mensaje-exito-tono` | `#D5EDD9` | Diálogo de mensaje de éxito: inicio del tono de fondo. |
| `--nn-mensaje-exito-texto` | `#0B4A2A` | Título de ese diálogo. |
| `--nn-mensaje-alerta-tono` | `#FFF0C2` | Diálogo de advertencia: inicio del tono de fondo. El título usa «aviso-texto». |
| `--nn-mensaje-error-tono` | `#FDDEDA` | Diálogo de error o de acción irreversible: inicio del tono de fondo. |
| `--nn-mensaje-error-texto` | `#7A150E` | Título de ese diálogo. |

### Texto

| Variable | Letra | Tamaño/renglón | Peso | Uso |
|---|---|---|---|---|
| `--nn-t-titulo-header` | Poppins | 34/42 | 600 | Título de la página. 30/38 desde 1180 px de ancho hacia abajo y 24/30 en celular. Uno por pantalla. |
| `--nn-t-titulo-ventana` | Poppins | 26/32 | 600 | Título de ventana. 22/28 si la ventana mide menos de 600 px de ancho y 18/24 al reducirse. |
| `--nn-t-titulo-barra` | Poppins | 18/24 | 600 | Título en la barra fija. |
| `--nn-t-seccion` | Poppins | 17/22 | 600 | Título de bloque dentro de una ventana o formulario. |
| `--nn-t-grupo` | Poppins | 16/23 | 600 | Título de un renglón o grupo de una lista. |
| `--nn-t-descripcion` | Poppins | 17/25 | 400 | Línea bajo el título del header. 15/22 en celular. |
| `--nn-t-cuerpo` | Poppins | 15/24 | 400 | Texto general, menú y campos. |
| `--nn-t-etiqueta` | Poppins | 15/20 | 500 | Nombre de un campo. |
| `--nn-t-boton` | Poppins | 15/24 | 600 | Botones. |
| `--nn-t-estado` | Poppins | 14/20 | 500 | Etiquetas de estado y encabezados de columna de captura. |
| `--nn-t-ayuda` | Poppins | 14/20 | 400 | Datos secundarios y ayudas. Es el tamaño mínimo. |
| `--nn-t-valor-grande` | Google Sans Code | 38/46 | 500 | El resultado principal de un panel. |
| `--nn-t-folio-grande` | Google Sans Code | 28/36 | 500 | Folio que encabeza una tarjeta. |
| `--nn-t-valor` | Google Sans Code | 18/26 | 500 | Captura y lectura de mediciones. Alineado a la derecha. |
| `--nn-t-resultado` | Google Sans Code | 16/24 | 600 | Resultado en una lista, en «primary». |
| `--nn-t-folio` | Google Sans Code | 15/24 | 500 | Folios, códigos y fechas en tablas. |
| `--nn-t-unidad` | Google Sans Code | 14/22 | 400 | Unidad, incertidumbre y límites, en «text-muted». |

### Esquinas

| Variable | Valor | Uso |
|---|---|---|
| `--nn-radius-sm` | `7px` | Etiquetas rectangulares pequeñas. |
| `--nn-radius-md` | `10px` | Gráficas pequeñas dentro de un panel. |
| `--nn-radius-lg` | `12px` | Botones, campos, folios y opciones del menú. |
| `--nn-radius-aviso` | `14px` | Avisos dentro de la página. |
| `--nn-radius-xl` | `18px` | Tarjetas, tablas, paneles, menús flotantes y placa del ícono. |
| `--nn-radius-2xl` | `24px` | Menú lateral, header y ventanas. |
| `--nn-radius-pill` | `99px` | Etiquetas de estado y barras de avance. |

### Sombras

| Variable | Valor | Uso |
|---|---|---|
| `--nn-shadow-tarjeta` | `0 1px 2px rgba(5, 42, 118, 0.05), 0 6px 16px rgba(5, 42, 118, 0.05)` | Tarjetas y tablas. Casi no se ve: solo despega el blanco del fondo. |
| `--nn-shadow-campo` | `inset 0 1px 1px rgba(20, 27, 51, 0.05)` | Campos: se sienten apenas hundidos. |
| `--nn-shadow-barra` | `0 6px 20px rgba(5, 42, 118, 0.22)` | Barra fija del header. |
| `--nn-shadow-flota` | `0 0 0 1px rgba(5, 42, 118, 0.06), 0 2px 6px rgba(5, 42, 118, 0.08), 0 28px 64px -16px rgba(2, 28, 82, 0.38)` | Menús flotantes, ayudas y avisos emergentes. |
| `--nn-shadow-ventana` | `0 28px 64px -16px rgba(2, 28, 82, 0.45)` | Ventanas. El −16px esconde la sombra a los lados y la deja caer abajo. |

### Espacios

| Variable | Valor | Uso |
|---|---|---|
| `--nn-space-1` | `4px` | Entre renglones de una misma lista. |
| `--nn-space-2` | `8px` | Ícono y texto; entre folios. |
| `--nn-space-3` | `12px` | Entre botones. |
| `--nn-space-4` | `16px` | Entre tarjetas; márgenes en celular; entre campos. |
| `--nn-space-5` | `20px` | Relleno vertical de tarjeta. |
| `--nn-space-6` | `24px` | Relleno horizontal de tarjeta; entre ícono y título del header. |
| `--nn-space-7` | `28px` | Relleno de ventana y separación entre sus bloques. |
| `--nn-space-8` | `32px` | Márgenes del header y del contenido en computadora. |
| `--nn-space-12` | `48px` | Aire al final de la página. |

### Tamaños

| Variable | Valor | Uso |
|---|---|---|
| `--nn-control` | `44px` | Alto mínimo de botones y de todo lo que se toca. |
| `--nn-control-alto` | `48px` | Alto de campos, del botón junto a un campo y de los botones del header. |
| `--nn-icono` | `20px` | Ícono de línea en botones y secciones. 22px en módulos del menú y 16px en etiquetas. |
| `--nn-placa` | `80px` | Placa blanca del header, con ícono de 64px. En celular 60 y 48; en la barra fija 44 y 36. |
| `--nn-menu-ancho` | `308px` | Menú lateral abierto. |
| `--nn-menu-plegado` | `84px` | Menú lateral plegado: solo íconos. |
| `--nn-menu-opcion` | `48px` | Alto de un módulo en el menú. Las secciones, 44px. |
| `--nn-difuminado` | `260px` | Cuánto baja el azul del header por detrás del contenido. 200px desde 900px de ancho hacia abajo. |
| `--nn-corte-cajon` | `900px` | A este ancho o menos, el menú es un cajón. |
| `--nn-corte-hoja` | `700px` | A este ancho o menos, la ventana sube desde abajo como hoja. |
| `--nn-corte-celular` | `600px` | A este ancho o menos, la ruta muestra un nivel y el botón secundario queda en ícono. |

### Movimiento

| Variable | Valor | Uso |
|---|---|---|
| `--nn-rapido` | `150ms` | Color de fondo al pasar el cursor y encogimiento al presionar (0.98). |
| `--nn-barra` | `180ms` | Barra fija y opacidad de las ventanas. |
| `--nn-cajon` | `200ms` | Menú en celular y menús flotantes. |
| `--nn-ventana` | `280ms` | Entrada de ventanas: suben 16px y crecen de 0.97 a 1. |
| `--nn-salida` | `cubic-bezier(0.2, 0.8, 0.2, 1)` | Curva de todo lo que entra: arranca rápido y frena suave. |
