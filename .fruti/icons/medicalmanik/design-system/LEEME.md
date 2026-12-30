# Sistema de diseño · Ecosistema Manik

Artifact público 28z6yfie6L8btocL8QBZi9 (versión 1798645999-e33e). `python3 build.py` genera `project/`, que es lo que está en línea.

- `barra_app.py`: la barra aprobada, compartida por EncabezadoApp y el esqueleto de las apps.
- `assets-subidos.json`: id de cada SVG subido y su huella. Si un sello de `../final/svg/` cambia, `build.py` se detiene hasta volver a subirlo.
- `tokens-2026-11-05.json`: tokens anteriores, con los colores por producto. Solo los leen `../arquitectura-marca` y `../impulsa-migracion`, documentos de noviembre.

## Puesta al día 2026-12-30
- Logotipo y sello madre sólidos. Ocho sellos nuevos, cuadro azul y objeto cian, en cuatro versiones cada uno.
- Se retiran 21 tokens `app-*`; entran `sello-objeto` y `sello-objeto-oscuro`. `header-height` pasa de 64 a 68.
- «Compras Manik» es Suscripciones y facturación. Entra Dental.
- Barra y selector: los aprobados en `../barra-final/`. CitaCalendario: los ocho indicadores aprobados.
- Decisiones de integración, no pedidas: por debajo de 1024 px la búsqueda baja de la barra a la página; Dental va al final del orden; la tarjeta del inicio marca con borde azul al pasar el cursor; la campana ya no queda tapada por su contador.
- Revisado en Chromium: cada muestra a 1000 y 360 px, el esqueleto a 1180, 900, 390 y 320, y la barra de 1400 a 320. Sin desbordes ni imágenes rotas. No probado con personas ni en teléfono real.
