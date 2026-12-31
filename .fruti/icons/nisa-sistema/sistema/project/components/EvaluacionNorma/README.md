# EvaluacionNorma

Ventana que compara cada resultado de una muestra con los límites de su norma. Aprobado el 31 de diciembre de 2026.

1. **Lee:** la marca recorre la escala mientras llegan los datos.
2. **Evalúa:** un parámetro a la vez; la marca se detiene en el valor y la fila dice el resultado.
3. **Concluye:** «Cumple con la norma», «No cumple con la norma» o «Evaluación incompleta».

- Igual al mínimo o al máximo: cumple (confirmado por el laboratorio el 2026-12-31). Un parámetro puede tener solo mínimo o solo máximo.
- Sin valor nunca cuenta como «cumple»: la fila dice «Falta».
- ND (no detectado) cumple si solo hay máximo. Supone que el límite de detección es menor que ese máximo.
- El resultado se calcula con los datos; la animación solo lo muestra. No se guarda ni se decide nada en la animación.
- De 0.2 a 0.95 s por parámetro, con cerca de 5 s en total. «Ver resultado» la salta. Con movimiento reducido aparece directo.
- Color, ícono y texto dicen lo mismo. El lector de pantalla anuncia el inicio y la conclusión, no cada fila.
- Sin conexión: «No se pudo evaluar» y «Reintentar».
- El consumidor provee: folio, norma y, por parámetro, nombre, unidad, valor o ND, mínimo y máximo.
