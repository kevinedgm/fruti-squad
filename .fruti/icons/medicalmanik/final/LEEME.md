# Ecosistema Manik · paquete final

MedicalManik es la aplicación principal y el sello madre. Las demás la complementan. Vigente desde el 2026-12-30: «El cuadro se vuelve el objeto», cuadro azul y objeto cian. El paquete anterior, todo en azul, está en `../sellos-azul-solido-archivo/`.

## Archivos
- `svg/<app>.svg`: desde 24 px. `-chico`: sin la M, para menos de 24 px. `-1tinta`: en `currentColor`. `-blanco`: para fondo oscuro, cuadro blanco con la M calada y objeto en #3ECEDD.
- Apps: expediente (carpeta), agenda (calendario), compras (carrito), farmacia (frasco), impulsa (megáfono), grupos (equipo), dental (muela) y administracion (engrane, interna).
- `svg/medicalmanik*.svg`: sello madre, logotipo y palabra. `svg/ecosistema*.svg`: emblema de seis cuadros.
- `png/`: 16, 32, 64, 128 y 512 (el de 16 usa `-chico`). `dibujos.json`: geometría. `tema.json`: colores y para quién es cada app.
- `python3 gen.py && node png.cjs` regenera todo.

## Reglas
1. El cuadro y la M son los del logotipo: no se recortan, tapan ni deforman. Las piezas que los rodean dicen qué app es.
2. El cuadro va en azul sólido #234899 con la M en #F8FAFD (8.17:1); el objeto, en cian #009BB0 (3.33:1 con blanco). El logotipo y el sello madre también son sólidos (decidido el 2026-12-30); el degradado queda solo como fondo de comunicación.
3. Ninguna app tiene color propio: se distinguen por el objeto y el nombre, siempre juntos.
4. Las piezas que siguen el contorno se separan 4.5 de 100 del cuadro.
5. Nombre: producto en 600 y «Manik» en 400, como manda el manual: **Agenda** Manik. «Suscripciones y facturación» no lleva «Manik». Sus archivos se llaman `compras*` para no romper rutas; reúne suscripciones, paquetes y facturación.
6. Sobre azul oscuro va `-blanco`: el azul sólido ahí se pierde (1.95:1 con #0F1C3F).
7. El cian #009BB0 no va en texto pequeño ni en botones.
8. Administración es interna: no aparece en el selector.
9. Para incrustar SVG en línea, cada archivo se usa una sola vez por página (comparten ids); si no, `<img>`.
10. Barra: ver `../barra-final`.

## Pendiente
- Falta saber si Dental reemplaza a Expediente.
- Llevar los sellos a la guía del ecosistema, los correos y las pantallas de Inicio (todavía muestran los anteriores). Sus generadores leen esta carpeta: al regenerarlos toman los nuevos.
- La tipografía original de la palabra MedicalManik no está identificada; los nombres de apps usan Outfit.
- No probados con personas ni en teléfono real.
