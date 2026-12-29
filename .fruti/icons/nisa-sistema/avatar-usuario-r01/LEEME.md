# Avatar de usuario · Nisa Nabani · r01 (propuesta 2026-12-29)

El sistema no permite subir fotos. Tres direcciones, por elegir:
1. **Persona de laboratorio:** ocho figuras, con o sin lentes. La elige cada usuario; nunca se asigna a partir del nombre.
2. **Iniciales con onda:** se genera con el nombre. Dos personas pueden compartir iniciales.
3. **Placa personal:** patrón simétrico de pocillos generado con el nombre. Mismo nombre, mismo dibujo; en producción conviene usar el id del usuario.

`node gen.cjs` → `avatar.html` y `svg/`. `avatar.cjs` sirve en página y en node: `avatar('persona'|'letras'|'placa', nombre, {peinado, lentes})`.
Fondo claro #DCE3F3 con borde #B1BFE2: evento = círculo de color lleno, división = cuadro, persona = círculo claro.
El SVG es decorativo (`aria-hidden`): el nombre va siempre escrito al lado o en la etiqueta del botón. Nombres de ejemplo: ficticios.
