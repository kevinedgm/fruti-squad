# CabeceraPaciente

Cabecera del paciente: sus alergias, quién es y sus signos. En Expediente, Farmacia y Dental. Alergias rediseñadas el 2026-12-30.

- **Alergias en una franja** a todo lo ancho, arriba del nombre. No es una píldora: así no se confunde con un estado ni con un botón, y nada más en la pantalla se ve igual.
- **Con alergias:** «error» relleno, texto blanco de 16 px y octágono, que se usa solo para esto. Con varias, se escriben todas, aunque ocupe dos renglones.
- **Sin alergias conocidas:** «surface-soft» con palomita.
- **Alergias sin registrar:** «aviso-soft» con triángulo y el botón «Registrar alergias». No es lo mismo que no tener: nadie ha preguntado.
- **Se queda fija al desplazarse,** para que siga a la vista al escribir la receta.
- **Nombre** en 600; edad y expediente en `body-sm`. La clave en 600: la I, la l y el 1 no se confunden.
- **Signos** con cifras del mismo ancho y la unidad aparte en «muted».
- El consumidor provee: datos del paciente, alergias (lista, ninguna o sin registrar) y últimos signos con fecha.
- **Falta definir** qué ve la asistente en Agenda. Propuesta: solo «Tiene alergias», sin decir cuáles.
