# Flujo · depurar render (jank, parpadeo, repintados)

1. **Ver qué se repinta**: DevTools → Rendering → Paint flashing durante la interacción. Áreas verdes grandes o constantes = pintura evitable.
2. **Ver capas**: Layer borders + panel Layers. ¿El elemento animado tiene capa propia? ¿Hay capas enormes o demasiadas (promoción implícita por solapamiento)?
3. **Ver layout**: en la traza, "Layout" dentro de tareas de JS o repetido por frame → thrashing o animación de geometría.
4. **Ver composición/GPU**: frames perdidos con el Main libre → raster/composición: `backdrop-filter`/`filter` grandes, DPR alto, overdraw, texturas.
5. **Corregir con la palanca mínima**:
   - geometría → `transform`/FLIP;
   - pintura → mover a capa propia solo durante la animación (`will-change` temporal) o cambiar el efecto;
   - thrashing → separar lecturas y escrituras;
   - capas de más → quitar `will-change` permanentes, aislar con `contain`, reducir tamaño/DPR;
   - fuera de pantalla → `content-visibility: auto`, pausar animaciones no visibles.
6. **Medir** antes/después (frame time p95 y paint por frame) y anotar en el informe.
