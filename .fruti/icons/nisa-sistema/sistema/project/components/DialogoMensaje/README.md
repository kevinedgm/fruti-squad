# DialogoMensaje

`nn-mensaje`: un mensaje que interrumpe. Aprobado el 2 de enero de 2027. Medidas y estructura: ver «Diálogos de mensaje» en la sección Estética.

| Uso | Cuándo |
|---|---|
| Éxito | El resultado trae un siguiente paso, como «Ver informe» |
| Confirmación | La acción firma o cambia el trabajo de otra persona |
| Advertencia | Se puede seguir, pero falta algo |
| Error | La acción falló. Dice qué quedó a salvo y ofrece «Reintentar» |
| Acción irreversible | No hay forma de regresar |
| Información | Algo impide trabajar como siempre |
| Sesión por cerrarse | Falta un minuto; lleva cuenta regresiva |

- **No se usa** para un resultado común («Cambios guardados»: va en el aviso de `Ventanas`), para errores de un campo (van junto al campo) ni para capturar datos (va una ventana).
- El título dice qué pasó o qué se pregunta. El texto, la consecuencia, en una o dos frases.
- Los botones dicen la acción: «Reintentar», no «Aceptar». Siempre son dos, y uno es la salida.
- Botón rojo solo en lo irreversible. Ahí «No se puede deshacer» va primero y el foco empieza en la salida.
- Esc equivale a la salida segura, nunca a cerrar sesión ni a continuar con datos incompletos.
- Nunca se abre sobre otra ventana: esa se cierra primero.
- Falta probarlo con lector de pantalla. Folios, correos y personas son inventados.
