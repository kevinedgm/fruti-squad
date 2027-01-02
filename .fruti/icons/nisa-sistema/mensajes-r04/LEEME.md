# Diálogos de mensaje · Nisa Nabani · r04 (señal al centro, compacta; aprobada el 2 ene 2027)

`python3 gen.py` → `mensajes.html`. El usuario eligió el tono suave de `../mensajes-r03` y pidió menos aire.
- En el sistema: clase `nn-mensaje` en `../estetica-r01/nisa.src.css` y componente `DialogoMensaje`. `svg/` y `mensajes.json` salen de `gen.py`.
- Señal de 64 px (antes 112), margen de 24 px, título de 20 px y 400 px de ancho.
- Botones en una fila: la salida a la izquierda y la acción principal a la derecha. Si no caben, se apilan.
- Botón rojo solo para lo irreversible, y ahí el foco empieza en la salida segura.
- No lleva header, así que no altera la regla del header rojo. Textos, folios y correos son inventados.
