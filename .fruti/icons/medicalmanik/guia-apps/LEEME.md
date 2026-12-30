# Guía de diseño de las aplicaciones (2026-12-30)

Pedido: «genera una guía de diseño pero nada más para lo que será lo de las aplicaciones». Cubre solo las ocho apps; deja fuera el directorio, los impresos y la publicidad.
`node saca.cjs && python3 gen.py` → `guia.html`.

- Los valores se leen de `../design-system/project/tokens.json`; los contrastes se calculan al generar. Indicadores de `../citas-final/`, esqueleto de `../shell-r03/`.
- Es una lectura del sistema de diseño, no otra fuente: si se contradicen, manda el sistema.
- Marcado «Por aprobar»: fondo discreto y consultorio activo. Al aprobarlos, quitar `PA` en `gen.py`.
- Letra, quiebres y `:hover` pasan por `../shell-r03/ajustes.py`; área segura, contraste, tacto y alergia viven en `../shell-r03/ajustes.css`.
- Fuera por ahora: funciones con IA (manual propio en `../manik-ia/`), panel lateral (sin diseñar), «En consulta» y «No asistió» (sin definir).
- Comprobado a 320, 390, 820 y 1280 px sin desbordes. Sin probar: lector de pantalla, teléfono real, personas.
