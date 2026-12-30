# Guía de diseño de las aplicaciones (2026-12-30)

Pedido: «genera una guía de diseño pero nada más para lo que será lo de las aplicaciones». Cubre solo las ocho apps; deja fuera el directorio, los impresos y la publicidad.
`node saca.cjs && python3 gen.py` → `guia.html`.

- Los valores se leen de `../design-system/project/tokens.json`; los contrastes se calculan al generar. Indicadores de `../citas-final/`, esqueleto de `../shell-r03/`.
- Es una lectura del sistema de diseño, no otra fuente: si se contradicen, manda el sistema.
- Marcado «Por aprobar»: fondo discreto y consultorio activo. Al aprobarlos, quitar `PA` en `gen.py`.
- Letra, quiebres y `:hover` pasan por `../shell-r03/ajustes.py`; área segura, contraste, tacto y alergia viven en `../shell-r03/ajustes.css`.
- Fuera por ahora: funciones con IA (manual propio en `../manik-ia/`), panel lateral (sin diseñar), «En consulta» y «No asistió» (sin definir).
- Comprobado a 320, 390, 820 y 1280 px sin desbordes. Sin probar: lector de pantalla, teléfono real, personas.

## Letra y aviso (2026-12-30, propuesta aplicada en guía y shell r03)
- **IBM Plex Sans para todo**, en lugar de Outfit + Lexend. Se compararon ocho en una tabla clínica: distingue I, l y 1, sus cifras miden lo mismo de origen y ocupa 8 % menos que Lexend (409 contra 444 px en la misma frase a 15 px).
- **Aviso ámbar:** fondo #FFEDC7, texto #7C3F00 (7.08:1; antes 4.57:1), punto #B45309. El ocre #A05C03 sobre #F6EFE6 se veía apagado.
- Viven en `../shell-r03/ajustes.py` hasta aprobarse; `tokens.json`, el sistema público y los iconos de `citas-final/` («No confirmó») siguen con los valores anteriores.

## Overlays y loaders (2026-12-30)
Secciones «Lo que aparece encima» (sustituye a «Diálogos») y «Mientras carga». Usan `../overlays-r01/piezas.py`. Las consecuencias de cada confirmación siguen por aprobar.
