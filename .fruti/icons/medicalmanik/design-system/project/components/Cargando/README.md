# Cargando

Cargando: qué se muestra mientras se espera. Se elige por cuánto dura. Aprobado 2026-12-30.

| Espera | Qué se muestra | Por qué |
| --- | --- | --- |
| Menos de 0.3 s | Nada | Un parpadeo se siente más lento que no ver nada |
| De 0.3 a 1 s | Línea bajo la barra, o el aro dentro del botón | Confirma que se recibió el toque |
| De 1 a 10 s | La forma de la pantalla | Se sabe qué viene y dónde |
| Más de 10 s | Avance con porcentaje y «Cancelar» | La persona decide si espera |

- **Un solo loader a la vez.** Varios girando parecen varios problemas.
- **Nunca se tapa toda la pantalla por una parte.** Si carga la tabla, el menú se sigue usando.
- **Siempre hay palabras:** «Guardando…», «Actualizando», «68 %, faltan unos 12 segundos».
- **Reducir movimiento:** el aro gira tres veces más lento; la línea y la forma se quedan quietas.
- **Accesibilidad:** `role="status"` con texto; `aria-busy` en el botón, que no se puede tocar dos veces.
