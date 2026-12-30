# BuscadorGeneral

Buscador general: pacientes, acciones y secciones de la app en un solo lugar. Aprobado 2026-12-30. Se prueba en AppShell.

- **Se abre** desde la búsqueda de la barra o con Ctrl K (⌘ K en Mac).
- **Teclado:** flechas para moverse, Enter para abrir, Esc para cerrar. El primer resultado ya está elegido.
- **No distingue acentos ni mayúsculas:** «andres» encuentra a Andrés.
- **Resultados por grupo,** con icono y, a la derecha, el dato que evita confundir homónimos (el expediente).
- **Sin resultados:** dice qué se buscó y propone otra palabra.
- **Celular:** ocupa toda la pantalla y no muestra las teclas.
- **Impulsa no lo lleva:** con dos secciones no hace falta.
- **Accesibilidad:** `combobox` con `listbox`; el elegido se anuncia con `aria-activedescendant`.
