# Ventanas

Lo que se abre encima de la página. Propuesta; conserva la anatomía de `Dialogo` y renueva material y movimiento.

| Pieza | Cuándo | Se cierra con |
|---|---|---|
| Ventana de trabajo | Capturar algo corto | Cerrar, Cancelar, Esc; si hay datos, pregunta |
| Confirmación | Solo lo que no se puede deshacer | «Conservar» o Esc |
| Panel lateral | Consultar un registro | Cerrar, Esc, clic fuera |
| Búsqueda | Llegar a un folio con «/» | Elegir, Esc, clic fuera |
| Menú de fila y filtro | Acciones u opciones | Elegir, Esc, clic fuera |
| Ayuda breve | Explicar un término | Esc, clic fuera |
| Aviso | Resultado de una acción | Solo, a los 6 s; 10 s con «Deshacer» |
| Proceso largo | Avance conocido | «Seguir trabajando» no lo detiene |

- `<dialog>` y `popover` nativos: el navegador encierra el foco, atiende Esc y lo devuelve.
- Nunca una ventana sobre otra: la duda de descartar aparece en el pie de la misma ventana.
- El aviso se pausa con el puntero o el foco y se mueve dentro de la ventana abierta; fuera quedaría sin poder tocarse.
- Hasta 600 px las ventanas suben desde abajo y los avisos van arriba.
- **Encabezado:** fondo azul de marca y el dibujo del ícono de la sección en grande, cortado por abajo. Es el mismo dibujo del ícono aprobado, no una ilustración nueva. Al abrir entra primero la pieza blanca y luego la lima, una sola vez.
- Encabezado rojo solo en lo que no se puede deshacer. La búsqueda no lleva: ahí manda el campo.
- Folio o código de muestra: etiqueta blanca, como la del frasco.
- Entrada de 260 ms; velo `rgba(2,20,60,.5)` con desenfoque de 3 px; radio 24.
