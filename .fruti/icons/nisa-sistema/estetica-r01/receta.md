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
