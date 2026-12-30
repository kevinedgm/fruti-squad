# Varios indicadores en una cita · r03 (Picto, 2026-12-30)

r01 (sólido) y r02 (línea, ficha, avance) no gustaron. Dato nuevo del usuario: en un horario puede aparecer más de un indicador (interpretado como varios indicadores de la misma cita, no varias citas).

Tres preguntas distintas, una respuesta por cada una; por eso el máximo es tres:
1. Respuesta u origen: programada, confirmo, no-confirmo o sin-cita.
2. Visita: en-sala, atendida o cancelada.
3. Signos: alerta.

Signos nuevos: campana (recordatorio sin respuesta), pulgar, «?», persona sentada, palomita, X, puerta con flecha, corazón con «!».

| Propuesta | A favor | En contra |
|---|---|---|
| 1 Cápsula | se lee como una pieza; cabe en 15 min y en semana | es la de más color |
| 2 Lugar fijo (recomendada) | la posición también informa; se recorre en columna | deja huecos; en semana se pierde el encabezado |
| 3 Paciente | la más limpia; muestra solo el estado actual | en 15 min no caben las iniciales; oculta si había confirmado; la alerta queda chica |

La barra lleva el color del estado actual, y violeta si llegó sin cita. El texto dice solo el estado actual; todo va en el `aria-label`.
`python3 gen.py` (requiere shapely). Personas ficticias. Sin prueba con asistentes ni en teléfono real.
