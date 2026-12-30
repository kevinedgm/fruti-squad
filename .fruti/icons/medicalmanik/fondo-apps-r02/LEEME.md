# Fondo sutil para las apps · ronda 2 (2026-12-30, por aprobar)

Pedido: el fondo va detrás de las aplicaciones, debe funcionar y ser sutil. Corrige la ronda 1, que lo dejaba solo en portada e Inicio.
`node saca.cjs && python3 gen.py` → `propuesta.html`, con las pantallas reales del sistema de diseño y tres intensidades.

- **Sutil (recomendada):** de #E6ECF8 a #DFF3F7, se apaga a #F5F7FB en 360 px. Texto secundario ≥6.16:1, enlaces ≥7.21:1.
- **Más presente:** de #D9E2F4 a #CFEEF3. Texto secundario ≥5.61:1.
- Va en la columna de contenido y no se desplaza. Barra, menú lateral, tarjetas y tablas siguen blancos.
- Los controles que se apoyan en el fondo llevan relleno blanco: el borde da 3.28:1 contra su interior, pero 2.76:1 contra el fondo sutil.
- Sin desbordes a 320, 390 y 1244. No probado en teléfono real ni con personas.
