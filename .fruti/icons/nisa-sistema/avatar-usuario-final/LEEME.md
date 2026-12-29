# Avatar de usuario · Nisa Nabani · FINAL (elegido 2026-12-29)

«1 · Persona de laboratorio». Reemplaza a `../nabi-avatar-final/` (cara de línea, se conserva como historial). Exploración: `../avatar-usuario-r01/`.
`node gen.cjs` → `svg/`, `png/`, `avatar.html`. En código: `avatar({figura, lentes, chico})`.

Reglas
1. Ocho figuras (corto, largo, chongo, coleta, rizado, barba, canas, cofia), cada una con o sin lentes: 16 combinaciones. Se guardan dos datos por usuario: `figura` y `lentes`.
2. La elige la persona. Nunca se asigna por nombre, puesto ni sexo.
3. Sin elegir: cofia sin lentes (propuesta nuestra; falta visto bueno del usuario).
4. 32 px o menos: versión `-chico`.
5. Las figuras se repiten entre personas: el nombre va siempre escrito junto al avatar. El SVG es decorativo.
6. Persona = círculo claro con borde; evento = círculo de color lleno; división = cuadro.
No probado: teléfono real, personas. Nombres de ejemplo ficticios.
