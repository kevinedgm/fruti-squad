# Tarjeta de público

Se construye antes de escribir o reescribir. Cada campo en una o dos líneas; lo inferido se marca **(supuesto)**.

## Dónde mirar (en este orden, y nada más)
1. README, landing y descripción del producto: qué promete y a quién.
2. Perfil de diseño / dirección de diseño si existen (p. ej. `.fruti/design/design-direction.yaml`): percepción buscada y antipatrones.
3. Textos existentes de la interfaz: vocabulario del dominio y tratamiento (tú/usted).
4. Modelos de datos, rutas y roles: quién usa qué (paciente, médico, admin…).
5. Soporte, FAQ o tickets si están en el repo: dudas y quejas reales.

## Plantilla

| Campo | Contenido |
|---|---|
| Quién | rol, contexto (lugar, dispositivo, momento del día) |
| Qué intenta lograr | la tarea, no la función |
| Qué sabe ya | nivel técnico y del dominio |
| Sus palabras | términos que usa (y los del equipo que NO entiende) |
| Tratamiento y región | tú / usted / vos; país o región; formalidad |
| Qué le preocupa | datos, dinero, salud, errores, la IA misma |
| Estado por momento | ver tabla siguiente |
| Voz del producto | 3–4 rasgos con su "pero no" (p. ej. cercana, pero no confianzuda) |
| Supuestos | lo que no se pudo confirmar |

## Estado emocional por momento

| Momento | Estado probable | Tono |
|---|---|---|
| Primera vez / onboarding | curiosidad, duda | acogedor, beneficio antes que función |
| Tarea frecuente | foco, prisa | mínimo, verbo primero |
| Espera | incertidumbre | qué pasa y cuánto falta |
| Error | frustración, a veces miedo | sobrio, causa + salida, sin culpa |
| Tema sensible (salud, dinero, pérdida) | preocupación | calma, precisión, nada de humor |
| Logro | alivio, satisfacción | cálido y breve |
| Vacío | desorientación | qué irá aquí y cómo empezar |

## Preguntar solo si cambia el texto
"¿Quién lo usa más: pacientes o personal clínico?" sí cambia todo. "¿Prefieres 'Guardar' o 'Guardar cambios'?" no se pregunta: se decide con la tarjeta.
