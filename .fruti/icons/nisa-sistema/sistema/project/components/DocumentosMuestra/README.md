# DocumentosMuestra

Dice si el informe, la enmienda y las traducciones de una muestra ya se generaron y ya se enviaron por correo. Propuesta, sin aprobar.

| Estado | Peso visual | Regla |
|---|---|---|
| Sin generar | El más fuerte: hoja punteada en amarillo | Se pidió y no tiene fecha de generado |
| Sin enviar | Medio: sobre con contorno azul | Generado sin fecha de envío |
| Enviado | Bajo: sobre con palomita, verde sin fondo | Tiene fecha de envío |

- Una columna por documento. Vacío: no se pidió.
- En la tabla, solo íconos: el dibujo dice el estado y el título de la columna, el documento. El nombre va en `title` y `aria-label`.
- Traducciones: hasta tres, un ícono por idioma, siempre en el mismo orden.
- Al tocar se abre el detalle: cada traducción cuelga del informe o de la enmienda de donde sale, con su acción.
- El consumidor provee, por documento: si se pidió, fecha de generado y fecha de envío; en traducciones, además, idioma y origen.
