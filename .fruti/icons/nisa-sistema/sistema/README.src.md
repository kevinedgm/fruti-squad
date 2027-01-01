# Nisa Nabani

Sistema de administración del laboratorio: recepción de muestras, bitácoras, fichas, informes, calidad, clientes y cobranza. Se usa durante toda la jornada, sobre todo en computadora. La interfaz es clara y densa: se escanea, se compara y se captura.

Estado: **aprobado el 31 de diciembre de 2026**.

**Para llevarlo al sistema real**, empezar por la sección **Implementación** (`implementacion.md`): orden de trabajo, archivos y qué no tocar.

**Para consultar el diseño**, ver la sección **Estética de Nisa Nabani**: trae la receta y todos los valores. El componente `Estetica` los muestra dibujados. `nisa.css` tiene lo mismo en código, listo para usar.

## Principios

- **Un azul y un acento.** El azul `primary` construye; el lima `pera` señala. Si dos cosas en lima compiten en la misma pantalla, una sobra. No cuenta el lima dentro de los íconos.
- **La forma dice el nivel.** Carpeta es módulo, separador es sección, hoja es registro.
- **El ícono nunca va solo.** Lo acompaña su nombre. Si no cabe, lleva `aria-label`.
- **Una acción principal por pantalla.** Dice qué se hace ahí: «Registrar muestra», no «Nuevo».
- **El color no carga solo con el significado.** Los estados llevan ícono y texto.

## App shell

Cuatro piezas, siempre en este orden: `MenuLateral`, `HeaderPagina`, `BarraFija` y contenido. `AppShell` las muestra juntas y funciona.

La franja azul marca el inicio de la página. Se difumina 260 px hacia abajo, por detrás del contenido, para que se lean como una sola pieza. No se repite ni se usa en tarjetas.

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
- Peso 600 en títulos y botones, 500 en nombres de campo, 400 en texto. Mínimo 14 px. Mayúscula solo al inicio.

## Forma y espacio

El radio crece con el tamaño: 12 en botones y campos, 18 en tarjetas, 24 en menú, header y ventanas. Las etiquetas de estado son píldoras. Margen interior de página: 32 px en computadora y 16 px en celular.

## Lenguaje

Español directo. Los botones llevan verbo y objeto. El título de la página es igual al nombre en el menú. Los errores dicen qué pasó y cómo resolverlo.

## Íconos

A color desde 24 px en header, portadas y tarjetas; de línea desde 20 px en el menú. Se asignan por número con `iconos.json`. No se recolorean ni se deforman.

El hexágono es de las membresías de bebidas alcohólicas (`InsigniaMembresia`).

## Origen

Los colores base y las letras vienen del sistema **NisaLab** (noviembre de 2026). Tamaños de letra, alturas, esquinas y sombras **cambiaron**: valen los de aquí. Ejemplos: el texto pasa de 14 a 15 px, los botones de 40 a 44 y las esquinas de botón de 6 a 12.

## Por confirmar

- Acciones y descripciones de cada sección: las de las muestras son ejemplos.
- Logo: se muestra un recuadro. En producción va el archivo oficial, sin redibujar.
- Falta probar en teléfono real, con lector de pantalla y con personas del laboratorio.
