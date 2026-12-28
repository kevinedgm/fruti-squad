# Sellos · color · r01 (aprobada la 1, Cuadro de luz, 2026-12-28; vigente en ../final)

Pedido: a quienes revisan no les agrada un color distinto por producto; experimentar con los colores de marca y el fondo de luz que pasó el usuario (radial cian 25 % en 76 % 20 % sobre azul al 10 %, borde azul al 10 %, radio 13, 46 px). Cinco propuestas.
`python3 gen.py` → `svg/<n>-<producto>.svg` y contrastes · `python3 pagina.py` → `propuesta.html`.

1 Cuadro de luz (receta exacta; 6.35:1 en el peor punto) · 2 Silueta de luz (borde al 55 %, 3.11:1 contra blanco) · 3 Azul y cian (4.51:1) · 4 Azul con luz (dibujo blanco, 3.07:1 en el punto más claro) · 5 Cuadro azul (3.31:1).
Recomendada: 1, y debajo de 32 px solo la silueta azul sin cuadro.
Azul sólido #234899 (vigente); la receta trae #23439C, el del manual anterior, y se respetó en el fondo.
Las 1 y 2 son para fondo claro; en oscuro faltaría versión. El color `--heading-brand` del CSS no se conoce: se supuso azul de marca.
Si se aprueba: `tema.json` deja de tener color por producto, el mosaico del ecosistema (seis colores) y los tokens `app-<producto>` del sistema de diseño también cambian, y la regla de la cruz siempre verde de Farmacia se reescribe (nunca roja se mantiene).
