# Íconos de tipos de evento · Nisa Nabani · r02 (propuesta 2026-12-29)

Pedido: «cada evento está asociado a un color». Mismos dibujos que `../eventos-r01`. `python3 gen.py` → `svg/` y `eventos.html`.
**Los colores son propuesta:** el usuario no ha dicho si ya existe una asignación. Se cambian en la tabla `COL` de `gen.py`.

| Tipo | Color |
|---|---|
| Anuncios | #A86A00 ámbar |
| Reunión/Toma de Muestra | #B02A95 magenta |
| Sistema de Gestión | #0E7F5F verde |
| Procesos técnicos | #1C6FD6 azul |
| Procesos Administrativos | #2F3645 grafito |
| Quejas/No Conformidades | #B01E1E rojo |

Medido (OKLab ×100): peor par 15.1 a simple vista (quejas/anuncios) y 7.8 con daltonismo rojo-verde (gestión/reunión), 5.3 con daltonismo azul-amarillo. Por eso el ícono y el nombre siempre acompañan al color.
Reglas: evento = círculo; división = cuadro. En el calendario, la tarjeta lleva el color al 9 % de fondo y al 38 % de borde; el texto va en oscuro. El rojo es de Quejas: no usarlo a la vez para otro aviso.
