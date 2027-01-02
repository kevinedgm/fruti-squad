# Ventanas

Lo que se abre encima de la página. Aprobado el 31 de diciembre de 2026.

| Pieza | Cuándo | Se cierra con |
|---|---|---|
| Ventana de trabajo | Capturar algo corto | Cerrar, Cancelar, Esc; si hay datos, pregunta |
| Diálogo de mensaje | Decidir algo o enterarse antes de seguir: ver `DialogoMensaje` | La salida o Esc |
| Panel lateral | Consultar un registro | Cerrar, Esc, clic fuera |
| Búsqueda | Llegar a un folio con «/» | Elegir, Esc, clic fuera |
| Menú de fila y filtro | Acciones u opciones | Elegir, Esc, clic fuera |
| Ayuda breve | Explicar un término | Esc, clic fuera |
| Aviso | Resultado de una acción | Solo, a los 6 s; 10 s con «Deshacer» |
| Proceso largo | Avance conocido | «Seguir trabajando» no lo detiene |

- `<dialog>` y `popover` nativos: el navegador encierra el foco, atiende Esc y lo devuelve.
- Nunca una ventana sobre otra: la duda de descartar aparece en el pie de la misma ventana.
- El aviso se pausa con el puntero o el foco y se mueve dentro de la ventana abierta; fuera quedaría sin poder tocarse.
- Hasta 600 px las ventanas suben desde abajo y los avisos van arriba. Los diálogos de mensaje quedan al centro.
- **Header:** placa blanca con ícono, título y folio. Nada más; el estatus se agrega solo al consultar. El azul se difumina por detrás del contenido, igual que en las páginas (aprobado el 1 de enero de 2027).
- El contenido va en una hoja blanca. Ahí dentro van el cliente, las instrucciones y, al final, el código del formato.
- Header rojo solo si la ventana captura algo y la acción no se puede deshacer. Para solo confirmar va `DialogoMensaje`. La búsqueda no lleva header: ahí manda el campo.
- Al desplazar, el header baja a 72 px y conserva el folio. Solo si sobran más de 170 px de contenido, para que no rebote.
- `EvaluacionNorma` conserva su header: ahí va la gráfica del análisis.
- Entrada de 260 ms; velo `rgba(2,20,60,.5)` con desenfoque de 3 px; radio 24.
