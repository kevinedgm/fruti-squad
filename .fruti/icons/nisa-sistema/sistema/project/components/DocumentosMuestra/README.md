# DocumentosMuestra

Dice si el informe, la enmienda y las traducciones de una muestra ya se generaron y ya se enviaron por correo. Aprobado el 2026-12-31.

| Estado | Peso visual | Regla |
|---|---|---|
| Sin generar | El más fuerte: hoja punteada blanca sobre terracota | Se pidió y no tiene fecha de generado |
| No enviado | Medio: hoja con sobre rojo tachado, sobre amarillo | Generado sin fecha de envío |
| Enviado | Bajo: hoja con sobre azul y palomita, sin fondo | Tiene fecha de envío |

- Una columna por documento. `---`: no se solicitó.
- En la tabla, solo íconos: el dibujo dice el estado y el título de la columna, el documento. El nombre va en `title` y `aria-label`.
- La hoja dice si el documento existe; el sobre, si salió el correo.
- Azul es enviado y amarillo es no enviado, como en la tabla actual del laboratorio.
- Traducciones: hasta tres, un ícono por idioma, siempre en el mismo orden.
- Al tocar se abre el detalle: cada traducción cuelga del informe o de la enmienda de donde sale, con su acción.
- El consumidor provee, por documento: si se pidió, fecha de generado y fecha de envío; en traducciones, además, idioma y origen.
