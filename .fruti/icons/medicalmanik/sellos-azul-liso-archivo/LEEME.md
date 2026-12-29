# Ecosistema Manik · paquete final

> **Archivado el 2026-12-29.** Lo reemplazó «El cuadro se vuelve el objeto», en `../final`. Solo historial.


MedicalManik es la aplicación principal y el sello madre. Las demás la complementan. Vigente desde el 2026-12-28: «Acercamiento», azul liso, sobre barra blanca. El paquete anterior está en `../sellos-cuadro-luz-archivo/`.

## Archivos
- `svg/<app>.svg`: cuadro azul, objeto blanco y M tenue. Para 32 px en adelante.
- `svg/<app>-chico.svg`: igual, sin la M. Para menos de 32 px.
- `svg/<app>-1tinta.svg`: en `currentColor`, con el objeto calado.
- Apps: expediente, agenda, compras, farmacia, impulsa, grupos, dental y administracion (interna).
- `svg/medicalmanik*.svg`: sello madre y logotipo. El cuadro lleva la luz del logotipo; la M y la palabra son las originales.
- `svg/ecosistema*.svg`: emblema de seis cuadros. `png/`: 16, 32, 64, 128 y 512 (el de 16 usa `-chico`).
- `dibujos.json`: geometría. `tema.json`: colores y para quién es cada app.
- `python3 gen.py && node png.cjs` regenera todo.

## Reglas
1. Solo MedicalManik lleva la M grande y el degradado. Las apps llevan la M al 14 % y azul liso #234899.
2. Ninguna app tiene color propio: se distinguen por el objeto y el nombre, siempre juntos.
3. El objeto se dibuja más grande que el cuadro. Un filo de 3.5 del color del cuadro lo cierra para que no se funda con un fondo blanco.
4. Nombre: producto en 400 y «Manik» en 600, juntos: Agenda**Manik**. «Suscripciones y facturación» no lleva «Manik»: es la cuenta del médico, no un producto.
5. Barra blanca. Sobre azul oscuro el cuadro se pierde (1.95:1 con #0F1C3F): ahí va la versión a una tinta en blanco.
6. El cian #00BDD0 es acento: no va de fondo de texto (2.29:1 con blanco).
7. Tamaños: barra 46 px (40 en celular), selector 48.
8. Administración es interna: no aparece en el selector.
9. Para incrustar SVG en línea, cada archivo se usa una sola vez por página (comparten ids); si no, `<img>`.

10. **Suscripciones y facturación** (antes Compras) lleva carrito. Nombre y dibujo aprobados el 2026-12-29. Sus archivos siguen llamándose `compras*` para no romper rutas. Reúne suscripciones, compra de paquetes y facturación; por eso se retiró el sello «Mis suscripciones».
11. En la barra va primero MedicalManik y luego la app, sin «Manik»: ver `../barra-final`.

## Pendiente
- Dental es provisional: falta saber si reemplaza a Expediente.
- Administración se dibujó para completar la familia; falta el visto bueno del usuario.
- Prevent se retiró: pasó a ser Impulsa.
- Llevar los sellos al sistema de diseño, la guía del ecosistema y la pantalla Inicio (todavía muestran los anteriores).
- La tipografía original de la palabra MedicalManik no está identificada; los nombres de apps usan Outfit.
