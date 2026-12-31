# Estética para el sistema real · Nisa Nabani · r01 (APROBADO 2026-12-31)

`valores.py` corrige los tokens; `../sistema/build.py` los escribe y llama a `gen.py`, que genera `nisa.css`, `ESTETICA.md`, `guia.html` y `ejemplo.html`. Se editan `nisa.src.css`, `receta.md` y `valores.py`; lo generado, no.
`node compara.cjs`: compara los estilos calculados de las pantallas aprobadas con `nisa.css` a 1360, 1000 y 390 px. Debe dar 0 diferencias.
