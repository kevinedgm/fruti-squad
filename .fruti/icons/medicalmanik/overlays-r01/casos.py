# Qué dice cada overlay y cada loader en las ocho apps. Datos ficticios. Las reglas de negocio son ejemplos por confirmar.
# dlg/lat: (título, subtítulo, [filas de campos], aviso al guardar). Un campo: (etiqueta, valor[, opcional]). Dos campos en una fila van juntos.
# con: (pregunta, consecuencia, verbo del botón, aviso, texto del menú)
C = lambda **k: k
CASOS = {
 'expediente': C(n='Expediente', frase='Abriendo tu consultorio', mueve='sube', grupo='Pacientes', cosa='Receta', archivo='Estudio de laboratorio.pdf',
  dlg=('Pedir estudio', 'Mariana Ruiz, expediente MR-0107', [[('Estudio', 'Perfil de lípidos')], [('Para el día', '12/11/2026'), ('Ayuno', '12 horas')]], 'Estudio pedido'),
  con=('¿Anular la receta de Mariana Ruiz?', 'La farmacia ya no podrá surtirla. No se puede deshacer.', 'Sí, anular', 'Receta anulada', 'Anular receta'),
  lat=('Editar datos', 'Mariana Ruiz', [[('Nombre completo', 'Mariana Ruiz')], [('Nacimiento', '04/03/1984'), ('Tipo de sangre', 'O+')], [('Teléfono', '555 0100')], [('Correo', '', 1)], [('Contacto de emergencia', 'Jorge Ruiz')], [('Ocupación', '', 1)]], 'Datos guardados')),
 'agenda': C(n='Agenda', frase='Buscando las citas de hoy', mueve='sube', grupo='Pacientes', cosa='Cita', archivo='Lista de pacientes.xlsx',
  dlg=('Nueva cita', 'Mariana Ruiz', [[('Motivo', 'Seguimiento')], [('Día', '12/11/2026'), ('Hora', '10:00')]], 'Cita guardada'),
  con=('¿Cancelar la cita de Jorge Salas?', 'Se le avisará y su horario quedará libre. Para recuperarla habrá que agendar otra.', 'Sí, cancelar cita', 'Cita cancelada', 'Cancelar cita'),
  lat=('Editar cita', 'Lucía Peña', [[('Paciente', 'Lucía Peña')], [('Día', '12/11/2026'), ('Hora', '10:30')], [('Médico', 'Dr. Luis M.')], [('Consultorio', 'Clínica Santa Lucía')], [('Motivo', 'Primera vez')], [('Teléfono', '555 0131')]], 'Cita guardada')),
 'compras': C(n='Suscripciones y facturación', frase='Abriendo tu cuenta', mueve='rueda', grupo='Facturas', cosa='Factura', archivo='Constancia fiscal.pdf',
  dlg=('Pedir factura', 'Suscripción mensual, diciembre', [[('RFC', 'XAXX010101000')], [('Uso', 'Gastos en general')], [('Correo', 'laura@ejemplo.mx')]], 'Factura pedida'),
  con=('¿Cancelar la factura A-0131?', 'Dejará de ser válida. Si la necesitas, habrá que pedir otra.', 'Sí, cancelar factura', 'Factura cancelada', 'Cancelar factura'),
  lat=('Datos fiscales', 'Se usan en tus próximas facturas', [[('Nombre o razón social', 'Laura M.')], [('RFC', 'XAXX010101000')], [('Código postal', '00000')], [('Régimen fiscal', 'Servicios profesionales')], [('Uso', 'Gastos en general')], [('Correo', 'laura@ejemplo.mx')], [('Teléfono', '', 1)]], 'Datos fiscales guardados')),
 'farmacia': C(n='Farmacia', frase='Revisando las recetas por surtir', mueve='baja', grupo='Pacientes', cosa='Receta', archivo='Factura de proveedor.pdf',
  dlg=('Surtir receta', 'Mariana Ruiz, 2 medicamentos', [[('Medicamento', 'Losartán 50 mg')], [('Piezas', '30'), ('Lote', 'L-2041')]], 'Receta surtida'),
  con=('¿Rechazar la receta de Jorge Salas?', 'Se avisará a quien la recetó y ya no se podrá surtir aquí. No se puede deshacer.', 'Sí, rechazar', 'Receta rechazada', 'Rechazar receta'),
  lat=('Entrada de producto', 'Losartán 50 mg', [[('Producto', 'Losartán 50 mg')], [('Lote', 'L-2058'), ('Caduca', '08/2028')], [('Piezas', '120'), ('Costo', '18.50')], [('Proveedor', 'Proveedor de ejemplo')], [('Notas', '', 1)]], 'Entrada guardada')),
 'impulsa': C(n='Impulsa', frase='Abriendo tus campañas', mueve='avanza', grupo='Campañas', cosa='Campaña', archivo='Imagen de campaña.png',
  dlg=('Nueva campaña', '', [[('Nombre', 'Vacuna de influenza')], [('Empieza', '15/11/2026'), ('Termina', '15/12/2026')]], 'Campaña guardada'),
  con=('¿Terminar la campaña Chequeo anual?', 'Dejará de llegar a 2 100 pacientes. No se puede reactivar.', 'Sí, terminar', 'Campaña terminada', 'Terminar campaña'),
  lat=('Editar campaña', 'Revisión de presión', [[('Nombre', 'Revisión de presión')], [('Público', 'Pacientes de más de 40 años')], [('Empieza', '01/11/2026'), ('Termina', '30/11/2026')], [('Mensaje', 'Ven a medir tu presión')], [('Consultorio', 'Clínica Santa Lucía')], [('Enlace', '', 1)]], 'Campaña guardada')),
 'grupos': C(n='Grupos', frase='Abriendo Grupo Del Valle', mueve='junta', grupo='Médicos', cosa='Médico', archivo='Lista de médicos.xlsx',
  dlg=('Invitar médico', 'Grupo Del Valle', [[('Nombre', 'Dra. Elena P.')], [('Correo', 'elena@ejemplo.mx')], [('Consultorio', 'Clínica Santa Lucía')]], 'Invitación enviada'),
  con=('¿Quitar el acceso a Dr. Raúl\u00a0T.?', 'Saldrá de Grupo Del Valle ahora mismo. Para volver necesitará otra invitación.', 'Sí, quitar acceso', 'Acceso retirado', 'Quitar acceso'),
  lat=('Editar médico', 'Dr. Luis M.', [[('Nombre', 'Dr. Luis M.')], [('Cédula', '0000000'), ('Rol', 'Dentista')], [('Especialidad', 'Ortodoncia')], [('Consultorio', 'Consultorio Del Valle')], [('Correo', 'luis@ejemplo.mx')], [('Teléfono', '555 0142')]], 'Médico guardado')),
 'dental': C(n='Dental', frase='Abriendo tus tratamientos', mueve='traza', grupo='Pacientes', cosa='Tratamiento', archivo='Radiografía.jpg',
  dlg=('Nuevo tratamiento', 'Mariana Ruiz, expediente MR-0107', [[('Tratamiento', 'Resina')], [('Diente', '26'), ('Próxima cita', '14/01/2027')]], 'Tratamiento guardado'),
  con=('¿Terminar el tratamiento de Jorge Salas?', 'La endodoncia quedará cerrada y no se podrán agregar sesiones. No se puede deshacer.', 'Sí, terminar', 'Tratamiento terminado', 'Terminar tratamiento'),
  lat=('Trabajo de laboratorio', 'Lucía Peña', [[('Trabajo', 'Corona')], [('Diente', '14'), ('Color', 'A2')], [('Material', 'Zirconia')], [('Laboratorio', 'Laboratorio de ejemplo')], [('Entrega', '08/01/2027')], [('Notas', '', 1)]], 'Trabajo guardado')),
 'administracion': C(n='Administración', frase='Revisando permisos', mueve='gira', grupo='Usuarios', cosa='Usuario', archivo='Usuarios.xlsx',
  dlg=('Nuevo usuario', '', [[('Nombre', 'Dra. Elena P.')], [('Correo', 'elena@ejemplo.mx')], [('Clínica o grupo', 'Grupo Del Valle')]], 'Usuario creado'),
  con=('¿Eliminar la cuenta de Dr. Luis\u00a0M.?', 'Perderá el acceso a todas las apps ahora mismo. No se puede deshacer.', 'Sí, eliminar', 'Cuenta eliminada', 'Eliminar cuenta'),
  lat=('Editar usuario', 'Ana R.', [[('Nombre', 'Ana R.')], [('Correo', 'ana@ejemplo.mx')], [('Rol', 'Asistente'), ('Apps', 'Agenda')], [('Clínica o grupo', 'Clínica Santa Lucía')], [('Teléfono', '555 0155')], [('Nota interna', '', 1)]], 'Usuario guardado')),
}

# ---- App shell: cada fila abre lo suyo ----
_DP = {'Mariana Ruiz': ('04/03/1984', 'O+', '555 0100', 'Jorge Ruiz'), 'Jorge Salas': ('11/06/1969', 'A+', '555 0112', 'Rosa Salas'), 'Lucía Peña': ('22/09/1997', 'O-', '555 0131', ''), 'Andrés Mora': ('15/01/1991', 'B+', '555 0198', '')}
_ROL = {'Dra. Laura M.': 'Médica', 'Dr. Luis M.': 'Dentista', 'Dra. Elena P.': 'Médica', 'Dr. Raúl T.': 'Médico', 'Ana R.': 'Asistente'}
LLEGADA = ('Registrar llegada', 'Andrés Mora, cita de las 11:00', [[('Hora de llegada', '10:52')], [('Teléfono', '555 0198')], [('Nota para el médico', '', 1)]], 'Llegada registrada')
_de = lambda n: ('de la ' if n.startswith('Dra.') else 'del ' if n.startswith('Dr.') else 'de ') + n.replace(' ', '\u00a0')
def fila(k, f):
    """(menú, diálogo o panel, confirmación) de una fila. menú: [(icono, texto, qué abre)]"""
    a, b, x, (tono, est) = f; de = _de(a); dp = _DP.get(a); fin = est in ('Surtida', 'Terminado', 'Terminada'); con = None
    if k == 'expediente':
        ed = ('Editar datos', a, [[('Nombre completo', a)], [('Nacimiento', dp[0]), ('Tipo de sangre', dp[1])], [('Teléfono', dp[2])], [('Correo', '', 1)], [('Contacto de emergencia', dp[3], 1)], [('Ocupación', '', 1)]], 'Datos guardados'); t = 'Editar datos'
        con = (f'¿Quitar este resultado {de}?', f'«{b}» saldrá de su expediente. Si fue un error, el laboratorio tendrá que enviarlo otra vez.', 'Sí, quitar', 'Resultado retirado', 'Quitar resultado')
    elif k == 'agenda':
        h, m = b.split(' · '); ed = ('Editar cita', a, [[('Paciente', a)], [('Día', '12/11/2026'), ('Hora', h)], [('Médico', m)], [('Consultorio', 'Clínica Santa Lucía')], [('Motivo', 'Seguimiento')], [('Teléfono', dp[2])]], 'Cita guardada'); t = 'Editar cita'
        con = (f'¿Cancelar la cita {de}?', 'Se le avisará y su horario quedará libre. Para recuperarla habrá que agendar otra.', 'Sí, cancelar cita', 'Cita cancelada', 'Cancelar cita')
    elif k == 'compras':
        ed = CASOS[k]['lat']; t = 'Datos fiscales'; con = (f'¿Cancelar la factura {a}?', *CASOS[k]['con'][1:])
    elif k == 'farmacia':
        ed = ('Surtir receta', f'{a}, {b}', CASOS[k]['dlg'][2], 'Receta surtida'); t = 'Surtir receta'; con = (f'¿Rechazar la receta {de}?', *CASOS[k]['con'][1:])
    elif k == 'impulsa':
        ed = ('Editar campaña', a, [[('Nombre', a)], [('Público', b)], [('Termina', x + '/2026')], [('Mensaje', 'Agenda tu consulta')], [('Consultorio', 'Clínica Santa Lucía')], [('Enlace', '', 1)], [('Notas', '', 1)]], 'Campaña guardada'); t = 'Editar campaña'
        con = (f'¿Terminar la campaña {a}?', f'Dejará de llegar a {b}. No se puede reactivar.', *CASOS[k]['con'][2:])
    elif k == 'grupos':
        ed = ('Editar médico', a, [[('Nombre', a)], [('Cédula', '0000000'), ('Rol', _ROL[a])], [('Especialidad', '', 1)], [('Consultorio', b)], [('Correo', '', 1)], [('Teléfono', '', 1)]], 'Médico guardado'); t = 'Editar médico'
        con = (f'¿Quitar el acceso {de}?', *CASOS[k]['con'][1:])
    elif k == 'dental':
        ed = ('Editar tratamiento', a, [[('Paciente', a)], [('Tratamiento', b)], [('Diente', '', 1), ('Material', '', 1)], [('Próxima cita', x)], [('Dentista', 'Dr. Luis M.')], [('Notas', '', 1)]], 'Tratamiento guardado'); t = 'Editar tratamiento'
        con = (f'¿Terminar el tratamiento {de}?', f'«{b}» quedará cerrado y no se podrán agregar sesiones. No se puede deshacer.', *CASOS[k]['con'][2:])
    else:
        ed = ('Editar usuario', a, [[('Nombre', a)], [('Correo', '', 1)], [('Rol', _ROL[a]), ('Apps', 'Agenda')], [('Clínica o grupo', b)], [('Teléfono', '', 1)], [('Nota interna', '', 1)]], 'Usuario guardado'); t = 'Editar usuario'
        con = (f'¿Eliminar la cuenta {de}?', *CASOS[k]['con'][1:])
    if fin: con = None
    men = ([] if fin and k in ('farmacia', 'dental', 'impulsa') else [('clip' if k == 'farmacia' else 'edit', t, 'ed')]) + [('download', 'Descargar', 'baja')] + ([('ban', con[4], 'con')] if con else [])
    return men, ed, con
