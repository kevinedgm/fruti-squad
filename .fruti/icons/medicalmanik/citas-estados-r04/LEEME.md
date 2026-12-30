# Estados de las citas, literales · r04 (Picto, 2026-12-30)

Propuesta. El usuario descartó r01 a r03 y pidió que cada icono haga referencia a lo que indica y se entienda fácil.

| Archivo | Dibujo | Confusión posible |
|---|---|---|
| programada | calendario | calendario en general; depende del contexto |
| confirmo | paciente con palomita | «usuario verificado» |
| no-confirmo | paciente con ? | ninguna fuerte |
| en-sala | paciente sentado | ninguna fuerte |
| atendida | expediente con palomita | «tarea terminada», que es lo mismo aquí |
| cancelada | calendario con X | programada, si se quita el color a 16 px |
| sin-cita | persona que entra caminando | «peatón» fuera de contexto |
| alerta | corazón con pulso y ! | ninguna fuerte |

- Persona = algo que hace el paciente. Calendario = la cita. Expediente = la consulta. Corazón = sus signos.
- Símbolos parecidos a los conocidos de Lucide (`user-check`, `calendar-x`, `clipboard-check`, `heart-pulse`), redibujados en relleno para 16 a 24 px.
- Hasta tres por cita. Primero va el estado actual, que además es el único con texto; la alerta va al final.
- Retícula de 24, relleno sólido: 24 en leyenda grande, 20 en el horario, 18 en citas de 15 min, 16 mínimo.
- Colores de r01, todos ≥4.5:1 sobre blanco y sobre su fondo suave. En `en-sala` los demás iconos van sobre #E2F3F5.
- `python3 gen.py` (requiere shapely). Personas ficticias. Sin prueba con asistentes ni en teléfono real.
