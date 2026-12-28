# Ecosistema Manik · paquete final

MedicalManik es la empresa y el sello madre. Cada producto se nombra «<Producto> Manik».

## Archivos
- `svg/<producto>.svg`: color, fondo transparente (los cortes son máscaras). Productos: medicalmanik (sello madre), expediente, agenda, compras, farmacia, impulsa, grupos, y la app interna administracion (engrane, grafito #3A4558; generada con `../sellos-i-r02/gen.py` y copiada aquí, no con `gen.py`, para no sumarla al mosaico).
- `svg/<producto>-1tinta.svg`: una tinta en `currentColor`; el dibujo de adentro queda calado.
- `svg/ecosistema.svg` / `ecosistema-1tinta.svg`: identificador del selector de apps (retícula 24, botón de interfaz).
- `png/<archivo>-{16,32,64,128,512}.png`: exportaciones en color con transparencia.
- `tema.json`: colores, para quién es cada producto y contrastes medidos.
- `gen.py <scratchpad>` regenera los SVG, `tema.json` y `lamina.html`; toma los dibujos de `../sellos-i-r02/interiores.json`. `node png.cjs` regenera `png/` y `lamina.png`; `lamina.png` es la vista general.

## Reglas
1. La M de pulso vive solo en el sello madre (y en el pin del directorio). Cada producto lleva adentro su propio dibujo blanco: renglones (Expediente), palomita (Agenda), conceptos con importe (Compras), cápsula (Farmacia), tendencia (Impulsa), dos personas (Grupos) y controles (Administración). Vigente desde el 2026-12-28; antes todos llevaban la M (`../sellos-a-m-archivo/`).
2. El rasgo de cada producto vive en el borde del cuadro y nunca toca el dibujo de adentro: silueta (carpeta, ticket, tarjeta detrás) o pieza separada por un corte (argollas, cruz, flecha).
3. El color de producto acompaña al nombre; nunca es la única señal.
4. La cruz de Farmacia va siempre en el verde del producto, nunca en rojo (emblema protegido).
5. El cian #00BDD0 es acento de marca: no se usa como fondo de texto ni como color de producto (2.29:1 con blanco).
6. El identificador del ecosistema es un emblema fijo de seis cuadros: no cambia si se suman productos; el selector sí muestra todas las apps.
8. Impulsa usa #504CA1, el violeta `accent-deep` que ya tiene su sistema en producción.
7. Nombre en interfaz: el producto en peso 600 y «Manik» en peso regular.

9. Administración Manik es interna: solo la ven cuentas de la empresa; queda fuera del mosaico y del orden de los seis.
10. Dos sellos en la misma página HTML en línea comparten ids de máscara: usar `<img>` o renombrar ids al incrustarlos.
11. Construcción del dibujo de adentro (retícula de 100): trazo de 12 a 13.6 (10 en los controles), separación mínima de 6, esquinas de 3.4. Tamaño mínimo 24 px.

## Pendiente
- Confirmar si existe un inicio de sesión único entre apps (la maqueta del selector lo menciona como supuesto).
- La tipografía de la palabra MedicalManik original no está identificada; las láminas usan Outfit.
