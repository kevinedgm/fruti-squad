# CitaCalendario

Cómo aparece una cita en los espacios del calendario de Expediente y de Agenda.

- **Iconos:** los ocho aprobados el 2026-12-30, en `../../../../citas-final/`. No usar Lucide para estos estados.
- **Anatomía:** tarjeta blanca con una barra izquierda de 4 px, texto a la izquierda e iconos a la derecha.
- **Estado actual** (uno a la vez, siempre el primer icono): Programada, Confirmó, No confirmó, En sala, Atendida o Cancelada. Da el color a la barra y es el único escrito con texto.
- **Se le suman:** Confirmó (si ya llegó o fue atendida), Sin cita y Alerta. Máximo tres; la alerta siempre al final, pegada a la orilla derecha.
- **Sin cita** pinta la barra de violeta aunque el estado actual sea otro.
- **Según la duración** (15 min = 24 px): 15 min muestra hora, paciente e iconos; 30 min suma el estado en texto; 60 min suma horario completo y motivo.
- **Vista de semana** (columna de unos 120 px): iconos arriba junto a la hora, luego nombre y motivo; el estado en texto solo desde 60 min. En 15 min solo caben el estado y la alerta; el resto se ve al abrir la cita. Ejemplo: `../../../../calendario/agenda.html`.
- **En sala** lleva fondo suave para que se note quién espera. **Cancelada** deja libre parte del espacio en la vista de día, con borde punteado y nombre tachado, para volver a agendar.
- **Accesibilidad:** cada cita es un botón cuyo `aria-label` dice hora, paciente, motivo y todos los indicadores, aunque no quepan a la vista. Colores ≥4.5:1 sobre blanco y sobre el fondo de En sala.
- **Pendiente de definir:** si «En consulta» y «No asistió», que estaban en versiones anteriores, siguen existiendo.
- El consumidor provee: hora de inicio y fin, paciente, motivo e indicadores en orden.
