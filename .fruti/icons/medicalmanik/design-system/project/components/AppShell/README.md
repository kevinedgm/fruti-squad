# AppShell

Esqueleto de las apps con 4 o más secciones: barra superior (EncabezadoApp), barra lateral (BarraLateral), contenido y pie. Versión vigente: 2026-12-30 (`../../../../shell-r03/`). La muestra funciona: abre un paciente, el botón principal, los tres puntos de una fila, la búsqueda u otra app.

- **Rejilla:** barra superior de `header-height` a todo el ancho; debajo, `sidebar-width` (264 px) o `rail-width` (72 px) y la columna de contenido, que se desplaza sola.
- **Contenido:** migas «Módulo › Submódulo» cuando hay submódulo; encabezado de página (`title-1`, una línea de contexto en «muted», acciones a la derecha: secundaria y luego la principal); área de trabajo en «surface» con borde «line» y `radius-2xl`.
- **Búsqueda:** es un botón que abre BuscadorGeneral, también con Ctrl K. Las apps de dos o tres secciones no la llevan.
- **Tablas:** la última columna es un botón de tres puntos que abre MenuAcciones. Una fila terminada no ofrece la acción irreversible.
- **Mientras carga:** cambiar de sección muestra una línea bajo la barra sin borrar lo anterior; cambiar de app muestra AperturaApp. La barra y el menú no parpadean.
- **Alergias:** en Expediente, Farmacia y Dental, la ficha del paciente empieza con su franja (CabeceraPaciente) y se queda fija al desplazarse.
- **Fondo** [por confirmar]: un tinte de #F0F3FB a #ECF6FA que se apaga a los 260 px sobre «canvas», solo en la zona de contenido.
- **Consultorio activo** [por confirmar]: arriba del menú, si la persona trabaja en más de uno.
- **Celular con muesca:** barra, menú, pie y avisos dejan libre la orilla (`env(safe-area-inset-*)`). Letra en `rem`, para que crezca con la del teléfono.
- **Pie** (`footer-height`, 44 px) dentro de la columna de contenido: app y versión, estado del sistema, aviso de privacidad, soporte; 13 px en «muted».
- **Tableta** (< `bp-cajon`): la barra lateral es un cajón desde la izquierda con botón de menú en la barra superior; velo `scrim`; se cierra con X, Esc o tocando fuera y el foco vuelve al botón. La búsqueda baja a la página, encima del área de trabajo.
- **Celular** (< `bp-celular`): la barra queda con menú, sello, nombre, avisos, aplicaciones y avatar; acciones de página a todo el ancho, tablas en filas de dos líneas.
- **Enlace «Saltar al contenido»** como primer elemento enfocable.
- **¿Qué navegación?** Se cuentan destinos, no acciones: 2 o 3 → AppPequena (pestañas); 4 a 7 → BarraLateral plana; módulos con submódulos → BarraLateral por módulos. Nunca tres niveles.
