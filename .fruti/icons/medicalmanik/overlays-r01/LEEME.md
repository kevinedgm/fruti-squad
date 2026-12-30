# Overlays y loaders de las apps · r01 (2026-12-30, aprobado 2026-12-30, integrado en guía y shell r03)

Pedido: «antes diseña overlays y loaders modernos». `python3 gen.py` → `overlays.html` (interactivo). Componentes en `flotantes.css` y `flotantes.js`; usa la letra, el ámbar y los ajustes de `../shell-r03/`.

- **Overlays:** diálogo, confirmación, panel lateral (resuelve el pendiente de 7 a 12 campos), buscador general (Ctrl K), menú de acciones y etiqueta. `<dialog>` y `popover` nativos. En celular, hoja inferior que se arrastra.
- **Loaders:** abrir app (la M se revela sin deformarse), forma de la pantalla, línea bajo la barra, actualizar, subir archivo y guardar. Se eligen por duración: 0.3, 1 y 10 s.
- Con cambios sin guardar, cerrar pregunta antes.
- Respeta menos movimiento, menos transparencia y colores forzados.
- **Ocho apps** (`casos.py`): mismas piezas; cambian sello, datos, archivo, pregunta de confirmación y movimiento del objeto cian (sube, rueda, baja, avanza, se junta, se traza, gira). Impulsa no lleva buscador porque tiene dos secciones. Las consecuencias escritas en las confirmaciones son ejemplos por confirmar.
- Sin resolver: «atrás» del teléfono no cierra overlays. Sin probar: iPhone, Safari, lector de pantalla, personas.
