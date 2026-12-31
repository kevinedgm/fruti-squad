# Íconos del menú · Nisa Nabani · r01 (propuesta 2026-12-31, sin aprobar)

Fuente: tablero de «Administración del menú» que pegó el usuario. 11 módulos visibles, 51 secciones; los 3 módulos ocultos no llevan ícono.
`python3 gen.py` → `svg/`, `sprite.svg` (símbolos `nn-<icono>`), `menu.json` (id de módulo y sección → ícono) y `menu.html`.

- 24 × 24, trazo 2, puntas redondas, `currentColor`: igual que el `g-icon` del encabezado. Sustituyen a los Boxicons (`bx`) de los módulos.
- 55 dibujos: 39 de Lucide 1.96.0 (licencia ISC) y 16 propios. Se parte de `../nabi-iconos-lab/seleccion.json`.
- Charola = recepción, libreta = bitácora, tabla = ficha. Encima va el producto: gota, manzana, brote, vaso o botella.
- Lo mismo se llama y se dibuja igual en todo el menú: «Versiones anteriores» repite el ícono de la sección vigente. Dentro de un módulo no se repite ninguno (gen.py lo comprueba).
- Mínimo 20 px, siempre con el nombre.

Confirmado por el usuario: «Clases» (barrica) y «Categorías» (capas) son las del mezcal.
Supuesto por confirmar: Clientes = empresas (edificio), para no repetir las personas de Usuarios.
