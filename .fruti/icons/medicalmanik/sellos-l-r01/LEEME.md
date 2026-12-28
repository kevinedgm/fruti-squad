# Sellos · línea · r01 (propuesta 2026-12-28, no elegida: se prefirieron las siluetas vigentes, ver ../sellos-i-r01)

Pedido: «vamos a rediseñar los sellos e las aplicaciones basados en el logo original», a partir de la página «Sellos con la M original».
`python3 gen.py` → `svg/` (7 en color y 7 a una tinta). `python3 pagina.py` → `propuesta.html`. `node ver.cjs salida.png 300` → vista rápida.

Concepto: la M queda solo en el sello madre. En cada producto, la línea del logo entra por la izquierda a la misma altura (57 a 70.7 de 100) y con el mismo grosor, y dibuja el producto. Impulsa es la única que no sale por la derecha: termina en flecha.
Cambios frente a `../final/`: el cuadro nunca se deforma (viewBox 0 0 100 100, sin piezas fuera), así que a igual tamaño el cuadro se ve 26 % más grande. Colores iguales, de `../final/tema.json`.
Rompe a propósito las reglas 1 y 2 de `../final/LEEME.md` (línea idéntica; rasgo en el borde). Si se aprueba, hay que cambiarlas.
Descartado en la ronda: objeto macizo con la M calada (repite la M y se empasta a 24 px).
Por revisar: Agenda ya no muestra calendario, solo la palomita · la línea interior del ticket casi se pierde a 16 px · probar con usuarios.
No reemplaza nada: siguen vigentes A (`../final/`) y B (`../sellos-b-r01/`).
