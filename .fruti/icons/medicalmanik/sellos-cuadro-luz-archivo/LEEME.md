# Archivo · cuadro de luz (vigente hasta el 2026-12-28; lo reemplazó «Acercamiento, azul liso» en `../final/`)

MedicalManik es la empresa y el sello madre. Cada producto se nombra «<Producto> Manik».

## Archivos
- `svg/<producto>.svg`: cuadro de luz (vigente desde 2026-12-28), con base blanca opaca para que sirva sobre cualquier fondo. Productos: expediente, agenda, compras, farmacia, impulsa, grupos, dental, prevent, suscripciones y la app interna administracion. `medicalmanik.svg` es el sello madre y no cambió.
- `svg/<producto>-silueta.svg`: silueta azul sin cuadro, para menos de 32 px.
- `svg/<producto>-1tinta.svg`: silueta en `currentColor`; el dibujo de adentro queda calado.
- `svg/ecosistema.svg` / `ecosistema-1tinta.svg`: identificador del selector de apps (retícula 24, botón de interfaz).
- `png/<archivo>-{16,32,64,128,512}.png`: con transparencia. El de 16 usa la silueta sin cuadro.
- `tema.json`: azul de marca, receta CSS del cuadro de luz (`cuadro_luz`) y para quién es cada producto.
- `python3 gen.py .` regenera SVG, `tema.json` y `lamina.html` a partir de `../sellos-i-r02/svg` y, para dental, prevent y suscripciones, `../inicio-demo-r01/svg`; `lamina.png` es la vista general.

## Reglas
1. La M de pulso vive solo en el sello madre (y en el pin del directorio). Cada producto lleva adentro su propio dibujo blanco: renglones (Expediente), palomita (Agenda), conceptos con importe (Compras), cápsula (Farmacia), tendencia (Impulsa), dos personas (Grupos) y controles (Administración). Vigente desde el 2026-12-28; antes todos llevaban la M (`../sellos-a-m-archivo/`).
2. El rasgo de cada producto vive en el borde del cuadro y nunca toca el dibujo de adentro: silueta (carpeta, ticket, tarjeta detrás) o pieza separada por un corte (argollas, cruz, flecha).
   Dental (diente), Prevent (corazón con cruz) y Suscripciones (tarjeta), aprobados el 2026-12-28, usan el objeto mismo como silueta, con un corte de 12.
3. Un solo color de marca para todos: silueta #234899 sobre cuadro de luz. Ningún producto tiene color propio; lo distinguen la silueta y el nombre, que van siempre juntos, también en celular. Los colores anteriores quedaron en `../sellos-i-r02/`.
4. La cruz de Farmacia va en el azul de marca, nunca en rojo (emblema protegido). Lo mismo la de Prevent.
5. El cian #00BDD0 es acento de marca: no se usa como fondo de texto ni como color de producto (2.29:1 con blanco).
6. El identificador del ecosistema es un emblema fijo de seis cuadros azules: no cambia si se suman productos; el selector sí muestra todas las apps.
8. Tamaños: barra 46 px (40 en celular), selector 46 px. De 32 px en adelante, cuadro de luz; por debajo, silueta sola.
7. Nombre en interfaz: el producto en peso 600 y «Manik» en peso regular.

9. Administración Manik es interna: solo la ven cuentas de la empresa; queda fuera del mosaico y del orden de los seis.
10. Dos sellos en la misma página HTML en línea comparten ids de máscara: usar `<img>` o renombrar ids al incrustarlos.
11. Construcción del dibujo de adentro (retícula de 100): trazo de 12 a 13.6 (10 en los controles), separación mínima de 6, esquinas de 3.4. Tamaño mínimo de la silueta 24 px; 16 solo en la pestaña del navegador.

## Pendiente
- Nombres: la pantalla Inicio dice «DentalManik», «ManikPrevent» y «AgendaManik en línea»; el patrón de este paquete es «<Producto> Manik». Falta decidir cuál manda.
- Prevent pasó a ser Impulsa (usuario, 2026-12-28): retirar `prevent*` de svg, png, `tema.json` y `gen.py` al reemplazar los finales.
- Confirmar si existe un inicio de sesión único entre apps (la maqueta del selector lo menciona como supuesto).
- La tipografía de la palabra MedicalManik original no está identificada; las láminas usan Outfit.
