# Menús, personas y contenido de ejemplo de las ocho apps. (icono, sección, pendientes, [submódulos])
# Expediente, Agenda e Impulsa: aprobados en shell-r02. Los demás son propuesta por confirmar.
L2 = ['Clínica Santa Lucía', 'Consultorio Del Valle']
S = lambda i, t, n=0, sub=(): [i, t, n, [list(x) for x in sub]]
APPS = {
 'expediente': dict(quien='laura', busca='Buscar paciente, expediente o CURP', lugares=L2, activo=['Clínico', 'Resultados'], cta='Pedir estudio', sub='2 resultados nuevos desde ayer',
  nav=[S('home', 'Hoy', 6), S('users', 'Pacientes'), S('steth', 'Consultas'), S('clock', 'Lista de espera', 3), S('pill', 'Clínico', 0, [('Recetas', 0), ('Órdenes de estudios', 0), ('Resultados', 2), ('Vacunas', 0)]), S('file', 'Documentos', 0, [('Consentimientos', 0), ('Certificados', 0), ('Plantillas', 0)]), S('bars', 'Reportes')],
  cols=['Paciente', 'Estudio', 'Recibido', 'Estado'], filas=[['Mariana Ruiz', 'Biometría hemática', '05/11 08:12', ['aviso', 'Por revisar']], ['Jorge Salas', 'Perfil de lípidos', '05/11 07:40', ['aviso', 'Por revisar']], ['Lucía Peña', 'Glucosa en ayuno', '04/11 17:05', ['exito', 'Revisado']], ['Andrés Mora', 'Química sanguínea', '04/11 12:30', ['exito', 'Revisado']]],
  avisos=[['flask', 'Llegó un resultado de Mariana Ruiz', 'Hace 10 min'], ['clock', 'Jorge Salas ya está en la sala de espera', 'Hace 25 min'], ['file', 'Falta firmar un consentimiento', 'Ayer']]),
 'agenda': dict(quien='ana', busca='Buscar paciente o cita', lugares=L2, activo=['Sala de espera'], cta='Registrar llegada', sub='3 pacientes en sala',
  nav=[S('home', 'Hoy'), S('cal', 'Calendario'), S('door', 'Sala de espera', 3), S('users', 'Pacientes'), S('bell', 'Recordatorios')],
  cols=['Paciente', 'Cita', 'Llegó', 'Estado'], filas=[['Mariana Ruiz', '10:00 · Dra. Laura M.', '09:48', ['info', 'En sala']], ['Jorge Salas', '10:30 · Dra. Laura M.', '10:05', ['info', 'En sala']], ['Lucía Peña', '10:30 · Dr. Luis M.', '10:12', ['info', 'En sala']], ['Andrés Mora', '11:00 · Dr. Luis M.', 'Sin registro', ['aviso', 'Sin llegar']]],
  avisos=[['cal', 'Lucía Peña confirmó su cita', 'Hace 5 min'], ['ban', 'Se canceló la cita de las 13:00', 'Hace 40 min']]),
 'compras': dict(quien='laura', busca='Buscar folio o concepto', lugares=[], activo=['Facturas'], cta='Pedir factura', sub='1 factura por revisar',
  nav=[S('home', 'Resumen'), S('award', 'Mi suscripción'), S('box', 'Paquetes'), S('wallet', 'Pagos'), S('receipt', 'Facturas', 1), S('file', 'Datos fiscales')],
  cols=['Folio', 'Concepto', 'Fecha', 'Estado'], filas=[['A-0142', 'Suscripción mensual', '01/12', ['aviso', 'Por revisar']], ['A-0131', 'Paquete de recordatorios', '18/11', ['exito', 'Emitida']], ['A-0127', 'Suscripción mensual', '01/11', ['exito', 'Emitida']], ['A-0110', 'Suscripción mensual', '01/10', ['exito', 'Emitida']]],
  avisos=[['receipt', 'Tu factura A-0142 necesita un dato fiscal', 'Hoy'], ['award', 'Tu suscripción se renueva el 1 de enero', 'Ayer']]),
 'farmacia': dict(quien='laura', busca='Buscar producto, receta o lote', lugares=L2, activo=['Recetas por surtir'], cta='Surtir receta', sub='3 recetas pendientes',
  nav=[S('pill', 'Recetas por surtir', 3), S('pos', 'Punto de venta'), S('box', 'Inventario'), S('in', 'Entradas'), S('hourglass', 'Lotes y caducidades', 2), S('bars', 'Reportes')],
  cols=['Paciente', 'Receta', 'Hora', 'Estado'], filas=[['Mariana Ruiz', '2 medicamentos', '09:15', ['aviso', 'Por surtir']], ['Jorge Salas', '1 medicamento', '09:40', ['aviso', 'Por surtir']], ['Lucía Peña', '3 medicamentos', '10:02', ['aviso', 'Por surtir']], ['Andrés Mora', '1 medicamento', '08:50', ['exito', 'Surtida']]],
  avisos=[['hourglass', '2 lotes caducan este mes', 'Hoy'], ['box', 'Quedan pocas piezas de un producto', 'Ayer']]),
 'impulsa': dict(quien='laura', busca='', lugares=[], activo=['Campañas'], cta='Nueva campaña', sub='3 campañas activas este mes',
  nav=[S('megaphone', 'Campañas'), S('bars', 'Resultados')],
  cols=['Campaña', 'Público', 'Termina', 'Estado'], filas=[['Revisión de presión', '1 240 pacientes', '30/11', ['exito', 'Activa']], ['Vacuna de influenza', '860 pacientes', '15/12', ['exito', 'Activa']], ['Chequeo anual', '2 100 pacientes', '31/12', ['exito', 'Activa']], ['Día del corazón', '980 pacientes', '29/09', ['info', 'Terminada']]],
  avisos=[['megaphone', 'Terminó la campaña Día del corazón', 'Ayer']]),
 'grupos': dict(quien='alex', busca='Buscar médico o consultorio', lugares=[], activo=['Médicos'], cta='Invitar médico', sub='4 médicos en Grupo Del Valle',
  nav=[S('home', 'Resumen'), S('steth', 'Médicos', 1), S('building', 'Consultorios'), S('shield', 'Usuarios y permisos'), S('sliders', 'Configuración')],
  cols=['Médico', 'Consultorio', 'Alta', 'Estado'], filas=[['Dra. Laura M.', 'Clínica Santa Lucía', '12/03', ['exito', 'Con acceso']], ['Dr. Luis M.', 'Consultorio Del Valle', '20/05', ['exito', 'Con acceso']], ['Dra. Elena P.', 'Clínica Santa Lucía', '02/12', ['aviso', 'Invitación enviada']], ['Dr. Raúl T.', 'Consultorio Del Valle', '14/08', ['exito', 'Con acceso']]],
  avisos=[['steth', 'Dra. Elena P. aún no acepta la invitación', 'Hoy']]),
 'dental': dict(quien='luis', busca='Buscar paciente o expediente', lugares=L2, activo=['Tratamientos'], cta='Nuevo tratamiento', sub='2 tratamientos en curso',
  nav=[S('home', 'Hoy', 4), S('users', 'Pacientes'), S('clip', 'Tratamientos'), S('receipt', 'Presupuestos', 1), S('flask', 'Trabajos de laboratorio'), S('bars', 'Reportes')],
  cols=['Paciente', 'Tratamiento', 'Próxima cita', 'Estado'], filas=[['Mariana Ruiz', 'Ortodoncia', '14/01', ['info', 'En curso']], ['Jorge Salas', 'Endodoncia', '08/01', ['info', 'En curso']], ['Lucía Peña', 'Corona', 'Por agendar', ['aviso', 'Falta cita']], ['Andrés Mora', 'Limpieza', 'Ninguna', ['exito', 'Terminado']]],
  avisos=[['flask', 'Llegó la corona de Lucía Peña', 'Hace 1 h'], ['receipt', 'Un presupuesto espera respuesta', 'Ayer']]),
 'administracion': dict(quien='interno', busca='Buscar usuario, clínica o grupo', lugares=[], activo=['Usuarios'], cta='Nuevo usuario', sub='Cuentas de todo el ecosistema',
  nav=[S('home', 'Resumen'), S('users', 'Usuarios'), S('building', 'Clínicas y grupos'), S('grid', 'Apps y permisos'), S('sliders', 'Configuración'), S('list', 'Bitácora')],
  cols=['Usuario', 'Clínica o grupo', 'Último acceso', 'Estado'], filas=[['Dra. Laura M.', 'Clínica Santa Lucía', 'Hoy 09:40', ['exito', 'Activo']], ['Dr. Luis M.', 'Consultorio Del Valle', 'Ayer 18:10', ['exito', 'Activo']], ['Ana R.', 'Clínica Santa Lucía', 'Hoy 08:55', ['exito', 'Activo']], ['Dra. Elena P.', 'Grupo Del Valle', 'Nunca', ['aviso', 'Invitación enviada']]],
  avisos=[['shield', 'Cambió un permiso en Grupo Del Valle', 'Hace 2 h']]),
}
QUIEN = {  # nombre, rol, avatar, apps con acceso, ¿perfil en el directorio?
 'laura': ('Dra. Laura M.', 'Médica', 'avatares-r01/svg/dra-mini.svg', ['expediente', 'agenda', 'compras', 'farmacia', 'impulsa'], True),
 'ana': ('Ana R.', 'Asistente', 'inicio-demo-r03/svg/equipo-mini.svg', ['agenda'], False),
 'luis': ('Dr. Luis M.', 'Dentista', 'avatares-r01/svg/dr-mini.svg', ['agenda', 'compras', 'farmacia', 'dental'], True),
 'alex': ('Alex M.', 'Administra el grupo', 'avatares-r01/svg/neutro-mini.svg', ['agenda', 'compras', 'grupos'], False),
 'interno': ('Alex M.', 'Equipo MedicalManik', 'avatares-r01/svg/neutro-mini.svg', ['administracion'], False),
}

# Pacientes ficticios. al: lista de alergias, [] = sin alergias conocidas, None = nadie lo ha preguntado.
_s = lambda p, f, g, k: [['Presión', p, 'mmHg'], ['Frecuencia cardiaca', f, 'lpm'], ['Glucosa', g, 'mg/dL'], ['Peso', k, 'kg']]
PACIENTES = {
 'Mariana Ruiz': dict(al=['penicilina'], d='42 años, expediente MR-0107', s=_s('120/80', '72', '104', '68.4'), c='12/10, control de presión. Continúa con el mismo tratamiento.'),
 'Jorge Salas': dict(al=[], d='57 años, expediente JS-0112', s=_s('134/86', '78', '118', '82.1'), c='30/09, revisión de laboratorio.'),
 'Lucía Peña': dict(al=None, d='29 años, expediente LP-0131', s=_s('110/70', '66', '92', '59.0'), c='Todavía no tiene consultas.'),
 'Andrés Mora': dict(al=['penicilina', 'látex', 'mariscos', 'ácido acetilsalicílico'], d='35 años, expediente AM-0098', s=_s('118/76', '70', '97', '74.3'), c='02/10, dolor de cabeza.')}
