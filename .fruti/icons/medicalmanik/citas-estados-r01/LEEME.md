# Estados de las citas · r01 (Picto, 2026-12-30)

Propuesta. Indicadores de 12 a 16 px para los horarios del calendario de Agenda y Expediente, y para la leyenda del panel «Programar».

| Archivo | Estado | Silueta | Color |
|---|---|---|---|
| programada | Agendada; sin respuesta al recordatorio | aro con reloj | #234899 |
| confirmo | Confirmó que viene | globo con palomita | #157C4A |
| no-confirmo | Respondió que no o no está segura | globo al revés con ? | #A05C03 |
| en-sala | Ya llegó; espera en sala | sillón | #00707F |
| atendida | Consulta terminada | disco con palomita | #4A5674 |
| cancelada | Se canceló la cita | cuadro con X | #BA3D4D |
| sin-cita | Llegó sin cita o es exprés | rayo | #6D3BB8 |
| alerta | Signos vitales fuera de rango | triángulo con ! | #B3192B |

- Todos los colores pasan 4.5:1 sobre blanco y sobre su fondo suave (`estados.json`). El generador se detiene si alguno falla.
- **No todo es estado.** «Sin cita» es cómo llegó (barra violeta) y puede convivir con En sala o Atendida. «Alerta» es un aviso clínico en la esquina; se suma y no cambia la barra.
- Siempre con texto; en 15 min el estado va en el `aria-label` y en la leyenda.
- Por qué no Lucide: `calendar-check`, `calendar-x` y `armchair` son de línea y con detalle interior; aquí manda la silueta a 14 px. Se conservan sus símbolos conocidos.
- Retícula de 16 y relleno sólido (no la de 24 en línea de Picto): por eso no aplica `check-icon`.
- Cambia respecto a `CitaCalendario` del sistema de diseño: «Sin respuesta» pasa a Programada; «No confirmó» ahora es una respuesta, no un plazo vencido; Terminada pasa a Atendida; se agrega Sin cita. Falta actualizarlo.
- `pip install shapely; python3 gen.py` regenera todo. Personas ficticias. Sin prueba con asistentes ni en teléfono real.
