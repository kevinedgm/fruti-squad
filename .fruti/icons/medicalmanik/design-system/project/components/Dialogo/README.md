# Dialogo

Diálogo: tarea corta que se termina sin salir de la vista. Versión vigente: 2026-12-30 (`../../../../overlays-r01/`). Se prueba en AppShell.

| Cuántos campos | Qué se usa | Ancho |
| --- | --- | --- |
| Ninguno | Confirmación | `dialog-sm`, 400 |
| De 1 a 6 | Diálogo | `dialog-md`, 560 |
| De 7 a 12, o hay que ver lo de atrás | PanelLateral | `panel-width`, 416 |
| Más de 12, varios grupos o pasos | Página | `form-max`, 640 |

- **Anatomía:** título con verbo y objeto, una línea de contexto, cerrar de 44 px; cuerpo, que es lo único que se desplaza; pie con «Cancelar» y el principal. Radio `radius-2xl`.
- **Detrás:** la página se oscurece y se desenfoca. Con «reducir transparencia», solo se oscurece.
- **Movimiento:** entra en 240 ms y sale en 150. Con «reducir movimiento», aparece sin deslizarse.
- **Celular (< 640 px):** hoja que sube desde abajo, con el principal arriba. Se cierra con la X, «Cancelar» o arrastrándola.
- **Foco:** al abrir va al primer campo; en una confirmación, al botón seguro. No sale del diálogo y al cerrar vuelve al botón que lo abrió. Usar `<dialog>` con `showModal()`.
- **Cerrar:** X, «Cancelar» o Esc. Con cambios sin guardar pregunta «¿Descartar los cambios?». Tocar fuera no cierra un formulario; sí una confirmación.
- **Nunca un diálogo sobre otro,** salvo la pregunta de descartar.
- **Guardar:** el botón muestra el aro y «Guardando…»; al terminar se cierra y AvisoBreve confirma. Si falla, sigue abierto con el error y los datos intactos.
- **Confirmación:** el título es la pregunta y el texto dice la consecuencia. El botón repite el verbo: «Sí, anular». Si la acción es cancelar, el otro dice «No, conservar». Nunca «Aceptar».
- **Si se puede deshacer, no se confirma:** se hace, y AvisoBreve ofrece «Deshacer». Falta confirmar [por confirmar] qué acciones de cada app son de verdad irreversibles.
