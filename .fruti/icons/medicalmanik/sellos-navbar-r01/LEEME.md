# Sellos en la barra de cada app · r01 (color aprobado: 1, Cuadro de luz; los cambios a EncabezadoApp siguen por llevar al sistema de diseño)

Pedido: «quiero ver como van a lucir en el navbar como deberían usarse en el navbar de cada app».
`python3 gen.py` → `navbar.html`: interactiva, cinco propuestas de `../sellos-color-r01` más la vigente, siete apps, selector, celular y usos. Barra según `EncabezadoApp` (64 px). Menús y búsquedas de ejemplo.

Cambios que pide a `EncabezadoApp` si se aprueba un solo color [propuesta]:
1. Sello con cuadro (1 y 5) a 46 px, 40 en celular; hoy 32–36. Las siluetas sin cuadro, 41 px (40 en celular).
2. En celular el nombre del producto se queda (hoy se oculta bajo `bp-celular`); solo se quita «Manik». Bajo 375 px de barra se oculta la campana y bajo 335 la lupa: falta decidir a dónde pasan.
3. Mosaico del ecosistema en azul, no en seis colores.
4. App actual en el selector con borde azul, no con «manik-soft»: el cuadro de luz se pierde encima.
5. Pestaña del navegador: silueta azul sin cuadro.
6. Perfil sin foto: avatar de `../avatares-r01` (36 px, círculo con borde azul al 20 %) en lugar de las iniciales sobre gris.
Comprobado: 320, 390 y 1240 px sin desborde en las seis variantes; selector con Esc y foco de regreso. Sin probar: lector de pantalla, teléfono real.
