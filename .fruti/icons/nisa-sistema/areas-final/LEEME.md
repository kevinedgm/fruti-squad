# Áreas de Nisa Nabani · sellos finales

«Primer plano», elegido el 2026-12-29 (`../areas-r03`). Un objeto grande y un color propio por división.

| Área | División del manual | Objeto | Color | Blanco encima |
|---|---|---|---|---|
| Aguas | Aguas | llave goteando | #0C8CB7 | 3.85:1 |
| Bebidas alcohólicas | Bebidas | botella y vaso | #3D67AE | 5.6:1 |
| Alimentos | Alimentos | queso | #CE5708 | 4.21:1 |
| Suelos | Agrícolas (confirmado) | pala en la tierra | #553739 | 10.54:1 |

- `svg/<area>.svg` desde 32 px; `-chico.svg` para 24 y menos; `-1tinta.svg` en `currentColor`, con el dibujo calado.
- `png/`: 16, 24, 32, 64, 128 y 512. `tema.json`: colores. `areas.html` y `lamina.png`: vista general.
- `python3 gen.py && node png.cjs` regenera todo.

## Reglas
1. El color identifica el área, nunca un estado. No se usa para texto en Aguas ni en Alimentos (menos de 4.5:1 con blanco).
2. El nombre siempre acompaña al sello: Aguas y Bebidas son dos azules y en chico se parecen.
3. Aguas y Alimentos van más oscuros que en el manual (#00B4D8, #F48C06) para que el dibujo blanco pase de 3:1.

## Pendiente
- Las otras cuatro divisiones del manual: Ambiental, Bebidas de agave, Farmacia y Consultoría.
- Confirmar si Bebidas alcohólicas incluye Bebidas de agave.
- El manual todavía muestra los íconos anteriores.
