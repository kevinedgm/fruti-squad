# AppShell

Marco de todas las pantallas: menú lateral, header, barra fija y contenido. La muestra funciona: abre módulos y secciones, pliega el menú y baja por la tabla.

- **Rejilla:** margen de 16 px, menú de `menu-ancho`, separación de 16 px y contenido. Plegado, el menú mide `menu-plegado`.
- **Orden:** menú, header, contenido. El contenido empieza `franja-solape` antes de que termine la franja, así la primera tarjeta la cruza.
- **Alineación:** el texto del header y el contenido comparten el mismo margen: 32 px en computadora, 16 px en celular.
- **Tableta y celular** (`corte-cajon`, 900 px): el menú es un cajón. Se cierra con X, Esc o tocando fuera; el foco entra al cajón y vuelve al botón.
- **Al cambiar de página:** el foco va al título y cambia el nombre de la pestaña.
- **Quien lo usa aporta:** logo, usuario, sucursal, página activa, título, descripción opcional y acciones.

Logo, personas, folios, descripciones y acciones son ejemplos.
