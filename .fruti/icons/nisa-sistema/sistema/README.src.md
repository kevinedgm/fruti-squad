# Nisa Nabani

Sistema de administración del laboratorio: recepción de muestras, bitácoras, fichas, informes, calidad, clientes y cobranza. Se usa durante toda la jornada, sobre todo en computadora. La interfaz es clara y densa: se escanea, se compara y se captura.

Estado: **propuesta del 31 de diciembre de 2026**. Los íconos están aprobados; el header y el app shell esperan visto bueno.

## Principios

- **Un azul y un acento.** El azul `primary` construye; el lima `pera` señala. Si dos cosas en lima compiten en la misma pantalla, una sobra. No cuenta el lima dentro de los íconos.
- **La forma dice el nivel.** Carpeta es módulo, separador es sección, hoja es registro.
- **El ícono nunca va solo.** Lo acompaña su nombre. Si no cabe, lleva `aria-label`.
- **Una acción principal por pantalla.** Dice qué se hace ahí: «Registrar muestra», no «Nuevo».
- **El color no carga solo con el significado.** Los estados llevan ícono y texto.

## App shell

Cuatro piezas, siempre en este orden: `MenuLateral`, `HeaderPagina`, `BarraFija` y contenido. `AppShell` las muestra juntas y funciona.

La franja azul marca el inicio de la página. El contenido la cruza 52 px para que se lean como una sola pieza. No se repite ni se usa en tarjetas.

## Color

- **Fondo** `bg`, **superficies** `surface`, separadas con `border`.
- **Texto** `text`; secundario `text-muted`.
- **Franja** de `primary-hover` a `franja`. Encima: blanco, `on-franja` para lo secundario y `franja-borde` para contornos.
- **Estados:** `conforme`, `fuera` y `alerta`, cada uno con su fondo suave. No se usan para decorar.
- Los colores de cada división viven solo en sus íconos de Principal.

Mínimos: 4.5:1 en texto y 3:1 en íconos y bordes de campos.

## Tipografía

- **Poppins** para todo lo que se lee: títulos, menú, botones y texto.
- **Google Sans Code** para lo que se mide, se compara o se copia: folios, resultados y límites. Ver «Valores y resultados».
- Peso 600 en títulos y botones, 400 en texto. Mayúscula solo al inicio.

## Forma y espacio

El radio crece con el tamaño: 8 en etiquetas, 12 en botones y campos, 18 en tarjetas, 24 en la franja y el menú. Margen interior de página: 32 px en computadora y 16 px en celular.

## Lenguaje

Español directo. Los botones llevan verbo y objeto. El título de la página es igual al nombre en el menú. Los errores dicen qué pasó y cómo resolverlo.

## Íconos

A color desde 24 px en header, portadas y tarjetas; de línea desde 20 px en el menú. Se asignan por número con `iconos.json`. No se recolorean ni se deforman.

El hexágono es de las membresías de bebidas alcohólicas (`InsigniaMembresia`, propuesta).

## Origen

- Colores, tipografía, estados, campos, diálogo, carga y tabla de resultados vienen del sistema **NisaLab** (noviembre de 2026).
- **Cambia respecto a NisaLab:** el título de página ahora lleva ícono y va sobre la franja; los radios son mayores; botones y campos pasan de 6 a 12 px.
- El menú, el header y la barra fija parten de la pantalla Principal actual.

## Por confirmar

- Acciones y descripciones de cada sección: las de las muestras son ejemplos.
- Logo: se muestra un recuadro. En producción va el archivo oficial, sin redibujar.
- Falta probar en teléfono real, con lector de pantalla y con personas del laboratorio.
