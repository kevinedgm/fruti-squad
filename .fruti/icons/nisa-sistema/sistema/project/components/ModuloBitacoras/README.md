# ModuloBitacoras

Pantalla de bitácoras de una división: buscar un folio, ver qué falta y abrir cada bitácora. Aprobado el 31 de diciembre de 2026.

- Vive dentro de AppShell, en Bebidas alcohólicas > Bitácoras. Usa su HeaderPagina: placa con el ícono de la bitácora, título, código y revisión. «Actualizar» va en el header.
- **Folios de hoy** en dos grupos: pendientes y completas. Cada rayita es una bitácora; llena, aprobada.
- **Un renglón por bitácora**, no por parámetro: una bitácora con cuatro parámetros lleva un solo botón.
- El botón dice lo que toca: Capturar, Continuar, Corregir, Revisar o Ver. Solo «Ver» va sin relleno.
- Estados: Sin capturar, En captura, Regresada, Por revisar, Aprobada.
- Sin resultado se dice con palabras; `---` queda reservado para «no se solicitó».
- «Folio NisaNabani» y «Folio de ingreso» son distintos y siempre llevan su nombre.
- Al cerrar la bitácora, el foco vuelve a su botón y el avance se actualiza.
