# Inicio según quién entra: médico y asistente · r03 (2026-12-28, propuesta sin aprobar)

Pedido: «si inicia sesión una asistente del médico, ella tiene acceso a agendamanik porque ella programa citas y demás». `python3 avatar.py && python3 gen.py` → `inicio.html`. La vista del médico es la de `../inicio-demo-r02`.

Tarea de la asistente: dar horario a quien llama, confirmar citas y registrar llegadas. Acción principal: agendar en el siguiente espacio libre.
- Solo ve AgendaManik; lo que no puede usar no aparece (ni bloqueado). Sin «Mi Médico Manik»: mismo criterio que `../panel-usuario-r1`.
- Ve tipo de visita y teléfono, no el motivo clínico, que solo ve el médico [propuesta de privacidad].
- «Ya confirmó» y «Ya llegó» cambian el estado con «Deshacer»; el médico ve «Ya está en la sala de espera».
- Agenda sin conexión: se avisa que no confirme horarios a ciegas.
- Avatar «equipo» [propuesta]: melena corta, cuello de camisa y gafete, sin bata.

Supuestos por confirmar: una asistente trabaja con un solo médico; existe el estado «en sala»; «y demás» no incluye cobros, recetas ni expediente.
Comprobado: 320, 390, 768, 1024 y 1440 px, dos roles y tres estados sin desborde; botones de 44 px o más; foco en «Deshacer» y de regreso. Sin probar: lector de pantalla, teléfono real, asistentes.
