# Avatares para perfiles sin foto · r01 (propuesta 2026-12-28, sin aprobar)

Pedido: «diseña un avatar para los perfiles que no tengan foto, uno para dra y dr».
`gen.py` → `svg/` · `node png.cjs` → `png/` · `pagina.py` → `avatares.html`.
Tres figuras (dra, dr y neutro, este último añadido porque la regla de FotoMedico lo pide) en tres formatos: cuadrado, `-3x4` (ficha) y `-mini` (40 px o menos, sin estetoscopio).
Reglas: sin rasgos; azul claro en la cara a propósito, no es un tono de piel; «Dra.» → dra, «Dr.» → dr, sin dato → neutro, nunca por el nombre; en círculo, borde de 1 px azul al 20 % para que la bata no se pierda en blanco; texto alternativo vacío si el nombre está al lado.
Descartada: bata azul (parece saco). Reemplazaría a `../directorio-ds/avatares/` (silueta gris, 2026-11-04) si se aprueba.
