# Sellos en movimiento · r01 (Picto, 2026-12-30)

Propuesta. `mueve.js`: `const v = mueve(svgEnLinea, 'agenda'); v()` lo reproduce una vez. `python3 gen.py` crea `propuesta.html`.

| App | Movimiento | ms |
|---|---|---|
| expediente | la carpeta se cierra y se abre | 640 |
| agenda | los aros se levantan y encajan, uno tras otro | 570 |
| compras | el carrito toma vuelo hacia atrás y vuelve (hacia adelante chocaba con el nombre en la barra) | 760 |
| farmacia | el frasco se destapa y se tapa | 640 |
| impulsa | dos ondas de sonido | 840 |
| grupos | el equipo se separa y se junta | 640 |
| dental | el diente se dibuja | 900 |
| administracion | el engrane da un cuarto de vuelta | 800 |

- El cuadro con la M no se mueve ni se deforma; solo en compras se mueve el conjunto.
- Una vez por gesto (cursor, foco o toque) y una al aparecer. Nunca en ciclo.
- Con «reducir movimiento» queda quieto. En reposo es igual al sello final.
- El SVG debe ir en línea; como `<img>` se ve quieto.
- Las duraciones superan la recomendación D6 de Picto (400 ms): son respuesta al gesto en el menú, no estados de la interfaz.
- La página de colores (`../m-objeto-color-r01`) se editó en el artefacto: el rebote igual para todos se cambió por estos movimientos.
