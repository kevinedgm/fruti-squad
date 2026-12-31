# Carga

Seis formas de esperar, según cuánto dura y qué se sabe. Aprobado el 31 de diciembre de 2026; reemplaza al símbolo Colonia.

| Espera | Se muestra |
|---|---|
| 0 a 0.3 s | Nada |
| 0.3 a 2 s | Silueta en tablas y fichas, línea en el header o carga en el botón |
| 2 a 10 s | Matraz con texto, o avance si se conoce |
| Más de 10 s | Avance que se puede mandar a segundo plano; un aviso al terminar |

- El texto dice qué se carga: «Abriendo bitácora», no «Cargando».
- El botón conserva su ancho e ignora el segundo clic.
- La zona que carga lleva `aria-busy`; el avance, `role="progressbar"` con su valor.
- Con movimiento reducido todo queda quieto y el texto informa.
