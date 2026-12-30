# App shell de las ocho apps · r03 (2026-12-30, por aprobar)

Pedido: «el diseño de app shell para todas las aplicaciones: navbar, sidebar, uso de logo y demás elementos». `python3 gen.py` → `shell.html` (interactivo). Parte de lo aprobado: esqueleto r02, barra final, sellos cian, avatares.

## Nuevo en esta ronda
- Menús de Suscripciones y facturación, Farmacia, Grupos, Dental y Administración (`apps.py`) [propuesta por confirmar].
- Paneles que funcionan: aplicaciones, avisos, cuenta y consultorio. Un solo mecanismo: abre bajo su botón, cierra con Esc o tocando fuera y devuelve el foco.
- Consultorio activo arriba del menú, solo si la persona tiene más de uno [propuesta; supuesto: un médico puede atender en varios].
- Contenido: con datos, cargando, vacío y sin conexión. El esqueleto no cambia.
- Fondo «Discreto» (`../fondo-apps-r03/`), todavía sin aprobar.
- Alergia (2026-12-30): franja fija al abrir un paciente en Expediente, Farmacia y Dental. Agenda no la muestra: falta decidir si asistentes deben verla.
- `ajustes.py` + `ajustes.css` (auditoría HIG): letra y quiebres en rem, área segura, más contraste, área táctil de 44 px y `:hover` solo con cursor.
- Uso del logo: un solo logo por pantalla, en la barra; excepción, el menú abierto en celular.
- Celular: la acción secundaria queda en icono para que la principal nunca baje de renglón. Hasta 374 px se compacta la barra.
- Administración solo la ve el equipo interno. AIRE de su sello: 0.015.

## Comprobado
Playwright a 320, 360, 390, 900 y 1360, más tableta y celular simulados: ocho apps con todos sus paneles, cajón, menú plegado y cuatro estados. Sin desbordes, choques de texto ni ids repetidos; Esc devuelve el foco.
Sin probar: lector de pantalla, teléfono real, personas.

## Al aprobar
Pasar a `../design-system/` (AppShell, BarraLateral, AppPequena, EncabezadoApp). `base.css` es copia de esos estilos.

## Overlays y loaders (aprobados e integrados 2026-12-30)
- `flotar.js` y `marco.css` ponen las piezas de `../overlays-r01/` dentro del marco. HTML compartido: `../overlays-r01/piezas.py`; textos por app y por fila: `../overlays-r01/casos.py`.
- El botón principal abre el diálogo, los tres puntos de cada fila abren el menú, la búsqueda abre el buscador (Ctrl K), cambiar de sección muestra la línea y cambiar de app muestra su apertura.
- **En la app real los diálogos usan `showModal()`.** Aquí se abren dentro del marco para verlos en los tres anchos.
- Los tiempos de carga de la demostración son simulados.
