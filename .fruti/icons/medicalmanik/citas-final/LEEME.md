# Estados de las citas · final (aprobados por el usuario, 2026-12-30)

Ocho iconos en `svg/` (retícula 24, `currentColor`) y `estados.json` (nombre, descripción, color, fondo suave). Se generan en `../citas-estados-r04/gen.py`. Los leen `../calendario/` y `../design-system/cita_calendario.py`.

- Cada cita tiene un **estado actual** (el primero): Programada, Confirmó, No confirmó, En sala, Atendida o Cancelada.
- Se le pueden sumar: Confirmó (si ya llegó o fue atendida), Sin cita y Alerta. Máximo tres; la alerta siempre al final.
- La barra lateral lleva el color del estado actual; violeta si llegó sin cita.
- Tamaños: 22 en la leyenda, 20 en vista de día, 18 en citas de 15 min y en semana, 16 mínimo.
