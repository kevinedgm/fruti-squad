# Cómo se regenera

1. `python3 manual/kit.py && node manual/png.cjs`: paquete de uso en `final/`.
2. `python3 manual/laminas.py && node manual/revisa.cjs <carpeta>`: manual de marca en HTML y PDF, con revisión.
3. `node manual/piezas.cjs && python3 manual/sistema.py && node manual/recursos.cjs`: sistema de diseño en `fuentes/sistema/`.
4. `node manual/previas.cjs <carpeta>`: revisa cada componente.
5. `python3 manual/indice.py <respuesta de subida>`: escribe el índice antes de publicar.

`fuentes/` no se versiona: lleva la letra y material del cliente.
