# Evaluación heurística de los estilos (2026-12-30)

Alcance: los estilos de `guia.html` (color, letra, botones, campos, estados, diálogos). No es un flujo de pago.
Método: 10 heurísticas de Nielsen, un solo evaluador, estilos medidos con Playwright a 1280 px y simulación de deuteranopia. La skill `ux-heuristics` no existe en esta sesión. Sin personas usuarias: los hallazgos son hipótesis de uso, salvo lo medido.
Severidad: 4 catástrofe, 3 grave, 2 menor, 1 cosmético, 0 sin problema.

| # | Heurística | Sev. | Hallazgo | Arreglo propuesto |
| --- | --- | --- | --- | --- |
| 1 | Estado visible del sistema | 2 | «Guardando…» se ve igual que un botón normal: falta el icono girando que pide `Boton`. El aviso breve («Cita guardada») se exige en `Dialogo`, pero no tiene diseño. | Agregar el giro; diseñar el aviso breve. |
| 2 | Lenguaje del mundo real | 0 | Verbos clínicos claros. | |
| 3 | Control y libertad | 2 | Hay confirmación para borrar, pero no un patrón de «Deshacer» para lo reversible. | Aviso breve con «Deshacer». |
| 4 | Consistencia | 2 | «El azul se toca», pero los iconos de los estados vacíos son azules y no se tocan. | Pasarlos a `muted` y acotar la regla a los controles. |
| 5 | Prevención de errores | 1 | El interruptor cambia al instante y mide 44 × 26; tocar su texto no lo acciona. | Que toda la fila lo accione, con 44 px de alto. |
| 6 | Reconocer antes que recordar | 3 | La alergia pesa lo mismo que «Revisado»: píldora de 13 px y fondo casi blanco (1.15:1). Con deuteranopia su color se parece al de «Por revisar». Su icono, una X, también significa cerrar y falló. | Tratamiento propio: relleno `error`, texto blanco (5.07:1), 15 px e icono de alerta. |
| 7 | Eficiencia de uso | 1 | Hay medida compacta de 36 px, pero ninguna regla de atajos de teclado. | Definirla al diseñar cada app. |
| 8 | Estética y minimalismo | 0 | Un solo color de acción y jerarquía clara. | |
| 9 | Reconocer y corregir errores | 0 | Borde doble, icono y mensaje con el límite. | |
| 10 | Ayuda | 2 | El botón deshabilitado no dice por qué, aunque la regla lo pide. El interruptor omite «Activado», que pide `Interruptor`. | Mostrar ambos textos en la guía. |

Medido: ningún texto por debajo de 4.5:1 (mínimo 4.57); foco visible de 2 px en los 12 controles probados; borde de campo 3.05:1 sobre `canvas`, apenas sobre el mínimo de 3:1.
Además: los contadores del menú y de la campana van a 11 y 12 px, bajo el piso de 13; los botones de icono de la barra miden 38 px de ancho, no 44, en pantallas de menos de 375 px (a 390 sí miden 44).

## Arreglado en la guía (2026-12-30)
- 6: alergia en franja propia, con «Sin alergias conocidas» y «Alergias sin registrar».
- 1 y 3: icono girando al guardar; aviso breve con «Deshacer».
- 4: iconos de estados vacíos y barras de espacio en gris; regla del azul acotada.
- 5 y 10: el interruptor dice su estado y toda la fila lo acciona; el botón deshabilitado dice por qué.
- Sin arreglar: 7 (atajos), contadores de 11 y 12 px y botones de 38 px de ancho en la barra de celular.
- Pendiente de llevar al sistema de diseño (`Estado`, `CabeceraPaciente`) y al shell r03: hoy todavía dicen alergia en píldora.
