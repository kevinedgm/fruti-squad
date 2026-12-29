# Áreas de Nisa Nabani · sellos finales

«Primer plano», elegido el 2026-12-29 (`../areas-r03`). Un objeto grande y un color propio por división.

| Área | División del manual | Objeto | Color | Blanco encima |
|---|---|---|---|---|
| Aguas | Aguas | llave goteando | #0C8CB7 | 3.85:1 |
| Bebidas alcohólicas | Bebidas | botella y vaso | #3D67AE | 5.6:1 |
| Alimentos | Alimentos | queso | #CE5708 | 4.21:1 |
| Suelos | Agrícolas (confirmado) | pala en la tierra | #553739 | 10.54:1 |
| Ambiental | Ambiental | chimenea y hoja | #2B8A00 | 4.43:1 |
| Bebidas de agave | Bebidas de agave | agave y vaso | #C2D225 | verde #0F4227 encima: 6.86:1 |
| Farmacia | Farmacia | frasco y cápsula | #3D0066 | 15.1:1 |
| Consultoría | Consultoría | informe y lupa | #052A76 | 13.13:1 |

- `svg/<area>.svg` desde 32 px; `-chico.svg` para 24 y menos; `-1tinta.svg` en `currentColor`, con el dibujo calado.
- `png/`: 16, 24, 32, 64, 128 y 512. `tema.json`: colores. `areas.html` y `lamina.png`: vista general.
- `python3 gen.py && node png.cjs` regenera todo.

## Reglas
1. El color identifica el área, nunca un estado. No se usa para texto en Aguas, Alimentos, Ambiental ni Bebidas de agave (menos de 4.5:1 con blanco).
2. El nombre siempre acompaña al sello: Aguas y Bebidas son dos azules y en chico se parecen.
3. Aguas, Alimentos y Ambiental van más oscuros que en el manual (#00B4D8, #F48C06, #38B000) para que el dibujo blanco pase de 3:1.

4. Bebidas de agave es el único con dibujo oscuro: el blanco sobre lima da 1.7:1. El manual también lo dibuja en verde.
5. La cruz de Farmacia nunca va en rojo (emblema protegido).
6. Tipografía: Poppins (usuario, 2026-12-29; es la del manual). Nombre del área en 600, textos en 400.

## Pendiente
- Definir qué va en Bebidas alcohólicas y qué en Bebidas de agave (el mezcal cabe en las dos).
- El manual todavía muestra los íconos anteriores.
