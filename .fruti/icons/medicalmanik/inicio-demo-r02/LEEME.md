# Rediseño de la pantalla Inicio · r02 (2026-12-28, propuesta sin aprobar)

Pedido: «mejora el diseño de esa pantalla». Punto de partida: `../inicio-demo-r01`. `python3 gen.py` → `inicio.html`.

Tarea: el médico abre Inicio para saber qué sigue y entrar a la aplicación correcta. Acción principal: abrir la siguiente consulta.
Problemas de la actual [lectura propia, sin datos de uso]: bloque azul casi vacío; seis botones «Abrir» iguales; secciones del directorio repetidas en menú y tarjetas; «Inicio» escrito tres veces; «Cerrar sesión» en el lugar más visible.
Cambios: siguiente consulta y citas del día · aplicación = tarjeta completa pulsable · el directorio muestra qué falta, ya no repite enlaces · Preferencias, sesión y perfil al pie del menú · sin barra superior en escritorio.
Estados: con citas, sin citas, agenda sin conexión (las aplicaciones siguen disponibles).

Supuestos por confirmar: Inicio puede leer las citas de Agenda; el sistema sabe qué secciones del perfil están completas; existe consulta sin cita previa.
Textos propuestos: descripción de ImpulsaManik; «Mi Médico Manik» separado (decisión 2026-11-12).
Comprobado: 320, 390, 768, 1024 y 1440 px en los tres estados, sin desborde y botones de 44 px o más; Esc y foco en el menú. Sin probar: lector de pantalla, teléfono real, médicos.
