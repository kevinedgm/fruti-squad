# Icono · estado del servicio

- Significado: estado de un servicio lanzable: apagado, despegando (arrancando), activo, falló.
- Categoría: estado (4 variantes de un mismo icono; una por estado).
- Uso (supuesto): junto al nombre de cada servicio en la lista, a 14–20 px, y a 24 px en el detalle.
- Familia: sólida como el logo (iconos/familia.md).
- Lucide: circle-check, circle-x, loader, power, power-off. Son de línea y genéricos: no sirven en la familia sólida.
- Confusiones a vigilar: triángulo de advertencia, flecha de subida, batería, cargador.
- Texto: el estado siempre va con texto visible («Activo», «Falló»…); el icono no lo sustituye.
- Accesibilidad: aria-hidden; el estado no puede depender solo del color (WCAG 1.4.1), lo cuenta la forma.
- Pendiente (unresolved, dueño Lima): no hay tokens semánticos de éxito ni error en la marca. Se usa --icono-acento para la energía y --icono-error con currentColor de respaldo.
