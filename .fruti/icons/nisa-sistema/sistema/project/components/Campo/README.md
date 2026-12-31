# Campo

`nn-campo` con un `<span>` para el nombre y `nn-c` para el control. Medidas: ver «Campos» en la sección Estética.

- **Medición:** clase `valor`. Google Sans Code 18, a la derecha. Usa `inputmode="decimal"` y acepta coma o punto.
- **Error:** `aria-invalid="true"` y un `nn-error` unido con `aria-describedby`. Dice qué se espera: «Debe estar entre 0 y 100».
- **Calculado:** `nn-calculado`, en un `<output>`. No recibe el foco.
- La unidad va junto al nombre o dentro, a la derecha.
