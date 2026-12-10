---
name: humanize
description: 'Humaniza un producto: entiende el proyecto y a su público, y reescribe textos y funciones con IA para que se sientan escritos y pensados por personas, con empatía y cercanía, sin tono robótico ni frases de plantilla. Úsala cuando el usuario diga "suena a IA", "se nota que lo escribió ChatGPT", "humaniza este texto", "hazlo más cálido/empático/cercano", "que conecte con el público", "el copy suena genérico", "la función de IA se siente artificial", "que la IA no se note", "microcopy", "mensajes de error", "tono de voz", o en inglés "sounds like AI", "make it more human", "the AI feature feels robotic". También cuando se escriben textos de interfaz, onboarding, notificaciones, correos o respuestas de un asistente. Mantiene la honestidad: la IA se integra con naturalidad, pero nunca finge ser una persona. Para jerarquía visual, ver refactoring-ui; para mensaje de marca, storybrand-messaging; para persuasión ética, influence-psychology.'
license: MIT
metadata:
  author: kevinedgm
  version: "1.0.0"
---

# Humanize · producto que se siente hecho por personas

Convierte textos y funciones que "suenan a IA" en experiencias que se sienten pensadas por alguien que conoce a quien las usa. Primero entiende el proyecto y a su público; después detecta las señales de texto generado y de IA "pegada" al producto, y las reescribe con empatía, especificidad y honestidad.

## Principio central

**La gente no rechaza la IA; rechaza sentirse procesada.** Un texto se siente artificial cuando podría estar en cualquier producto, cuando habla de sí mismo en lugar de la situación de quien lee, y cuando suena igual en un error que en una celebración. Una función con IA se siente artificial cuando presume su mecanismo ("✨ con IA") en lugar de resolver, cuando afirma con más seguridad de la que tiene, o cuando no deja corregir. Humanizar es: **conocer a la persona, hablar de su situación con sus palabras, decir solo lo necesario, y dejar que la IA trabaje en silencio sin mentir sobre lo que es.**

### La línea que no se cruza

Que la IA pase desapercibida significa **sin fricción, sin jerga y sin tono robótico**, no engaño. La skill nunca hace que un bot finja ser una persona, ni firma con nombre humano algo que generó un modelo, ni oculta la IA donde la persona necesita saberlo para decidir o donde la ley lo exige. Detalle y ejemplos en [references/transparencia.md](references/transparencia.md).

## Puntuación

**Meta: 10/10.** Puntúa con las 10 filas del Diagnóstico rápido: `puntuación = aprobadas` (cada fila vale 1).
- **9-10**: se siente escrito por alguien del equipo que conoce al público; la IA ayuda sin anunciarse y es honesta cuando importa.
- **5-8**: correcto pero genérico; quedan señales de IA o el tono no cambia según el momento.
- **≤4**: suena a plantilla o a chatbot; la función de IA se presenta como truco o promete más de lo que hace.

Di siempre la puntuación antes y después, qué filas fallaron y la corrección de cada una.

## Proceso

1. **Entender el proyecto y al público** (sección 1). Sin tarjeta de público no se reescribe nada.
2. **Inventariar** las superficies: textos de interfaz, errores, vacíos, confirmaciones, onboarding, notificaciones, correos, landing, y cada función que usa IA (resúmenes, sugerencias, chat, autocompletado, clasificación).
3. **Diagnosticar** con `node scripts/detectar-senales.mjs <archivos>` (señales deterministas) y después con las secciones 2 y 4 (juicio).
4. **Reescribir** con la voz del producto y el tono del momento (sección 3) y rediseñar la integración de la IA (sección 4), respetando la sección 5.
5. **Verificar** con las pruebas de la sección 6 y entregar antes/después con la puntuación.

Si el proyecto tiene Fruti Squad: los textos de una pantalla los aplica Mango; los de una pieza del sistema van como pedido a su dueño; las páginas del Design Hub, Mora. Esta skill aporta el criterio, no se salta esa propiedad.

## 1. Conocer al público

**Concepto:** no se puede ser empático con alguien abstracto. Antes de escribir, construye una **tarjeta de público** a partir del proyecto: README, landing, docs de producto, perfil de diseño, textos existentes, datos y rutas que revelan quién usa qué.

**Por qué funciona:** el mismo mensaje ("Tu sesión expiró") cae distinto en una doctora entre consultas, en un paciente ansioso o en un administrador técnico. La empatía es ajustar el texto al estado de quien lee, y eso requiere saber quién es y en qué momento está.

**Claves:**
- Quién es, qué intenta lograr, qué sabe ya, qué palabras usa (no las del equipo).
- **Estado emocional por momento**: tranquilo, con prisa, preocupado, frustrado, celebrando. El tono cambia por momento; la voz no.
- Tratamiento (tú/usted/vos) y registro del país o región; nunca mezclarlos.
- Qué le da miedo o desconfianza (datos, errores, costos, la propia IA).
- Lo que no se puede deducir del proyecto se marca como supuesto; pregunta solo si cambia el texto.

| Contexto | Aplicación | Ejemplo |
|---|---|---|
| Producto clínico | Público con poco tiempo y alta responsabilidad | Mensajes de una línea, verbo primero, sin humor |
| App de consumo | Público variado, primera vez | Explicar el beneficio antes que la función |
| Herramienta interna | Expertos que repiten tareas | Precisión y atajos; cero relleno |

Plantilla y cómo inferirla: [references/tarjeta-de-publico.md](references/tarjeta-de-publico.md).

## 2. Señales de "hecho por IA"

**Concepto:** los textos generados comparten patrones reconocibles. Uno solo no delata; juntos, sí. El objetivo no es "engañar a un detector", sino quitar lo que hace que un texto se sienta impersonal.

**Claves (las más frecuentes):**
- Vocabulario inflado: "potencia", "desbloquea", "revoluciona", "sin fisuras", "en el vertiginoso mundo actual", "sumérgete", "elevar tu experiencia".
- Estructuras de plantilla: "No es solo X, es Y"; tríadas por inercia ("rápido, seguro y eficiente"); cierre que resume lo que acabas de leer; "En resumen,".
- Entusiasmo genérico: "¡Claro!", "¡Excelente pregunta!", exclamaciones en serie, emojis decorativos (✨🚀).
- Simetría excesiva: todas las frases del mismo largo, listas de 3 o 5 por defecto, guiones largos por todas partes.
- Frases intercambiables: si el texto vale para cualquier producto, no es de este.
- En español: calcos del inglés ("hacer sentido", "en orden de", "aplicar para"), mayúsculas de título en encabezados, pasivas ("ha sido generado"), "usted" y "tú" mezclados.

Catálogo con reescrituras: [references/senales-de-ia.md](references/senales-de-ia.md).

## 3. Escribir con empatía

**Concepto:** empatía en un texto es **reconocer la situación de quien lee y darle lo que necesita para seguir**, con sus palabras y en el largo justo.

**Por qué funciona:** la persona no lee para admirar el producto; lee para saber qué pasa y qué hacer. Un texto que nombra su situación ("Tu pago no pasó") y le da salida ("Prueba con otra tarjeta o inténtalo en 10 minutos") se siente atendido; uno que habla del sistema ("Error de procesamiento") se siente máquina.

**Claves:**
- Habla de la persona y de su tarea, no del producto ni de la tecnología.
- Concreto antes que abstracto: números, nombres, plazos reales.
- Errores sin culpa, con causa y salida. Nunca "algo salió mal" sin siguiente paso.
- El tono acompaña el momento: sobrio en errores y temas sensibles, cálido en logros, breve en tareas repetidas.
- Varía el ritmo: una frase corta después de una larga. Lee en voz alta.
- Una voz estable (3-4 rasgos: p. ej. "clara, cercana, sin prisa, nunca condescendiente") con tono que cambia por momento.

| Momento | Robótico | Humano |
|---|---|---|
| Error | "Error 403: acceso denegado." | "No tienes permiso para ver este expediente. Pídeselo a quien lo creó." |
| Vacío | "No hay datos disponibles." | "Aún no tienes citas esta semana. Cuando agendes una, aparecerá aquí." |
| Éxito | "¡Operación completada con éxito! 🎉" | "Listo, la receta quedó enviada a la farmacia." |

Voz, tono por momento y patrones de microcopy: [references/voz-y-tono.md](references/voz-y-tono.md).

## 4. IA integrada sin sentirse artificial

**Concepto:** la IA se siente natural cuando se presenta como **lo que hace por la persona**, no como una tecnología; cuando su seguridad coincide con su acierto; y cuando la persona puede corregirla.

**Claves:**
- **Resultado antes que mecanismo**: "Te sugerimos estos horarios" en lugar de "✨ Horarios generados con IA".
- **Sugerir, no imponer**: borradores editables, defaults que se pueden cambiar, deshacer siempre a mano.
- **Confianza calibrada**: si puede equivocarse, que el texto lo admita en una línea ("Revisa los montos antes de enviar"); muestra en qué se basó.
- **Explicar brevemente el porqué** cuando la persona lo necesita ("Porque esta semana tienes 3 citas los martes").
- **Fallar con gracia**: si no sabe, lo dice y ofrece el camino manual; nunca inventa.
- **Sin personalidad falsa**: nada de "¡Hola! Soy Ana, tu asistente 😊" si Ana no existe; nada de "estoy pensando…" teatral.
- **Esperas humanas**: mostrar progreso real o el resultado en streaming; no frases de relleno.
- **Memoria y datos con permiso**: decir qué se usa y para qué antes de usarlo.

| Función | Artificial | Integrada |
|---|---|---|
| Resumen | Botón "Resumir con IA ✨" | "Resumen de la consulta" con enlace "ver nota completa" y "editar" |
| Sugerencia | Modal "La IA recomienda…" | Opción preseleccionada discreta con "por qué" al pasar el cursor |
| Chat | "¡Soy tu asistente inteligente! ¿En qué puedo ayudarte hoy?" | "Pregunta sobre tus facturas. Respondo con tus datos; un asesor revisa lo que no sepa." |

Patrones completos (basados en las guías de interacción humano-IA de Microsoft y en People + AI de Google): [references/ia-integrada.md](references/ia-integrada.md).

## 5. Transparencia sin fricción

**Concepto:** se puede integrar la IA sin anunciarla en cada esquina y, a la vez, ser honesto donde importa. La regla: **no hace falta etiquetar la herramienta; sí hace falta no mentir sobre quién habla ni ocultar lo que la persona necesita saber.**

**Claves:**
- Etiqueta breve y una sola vez donde la persona interactúa con un sistema automático (chat, voz) o recibe contenido generado que podría tomar como escrito por alguien.
- Decisiones que afectan a la persona (crédito, salud, empleo): decir que interviene un sistema automático y cómo pedir revisión humana.
- Nunca: bot con nombre y foto de persona que niega ser bot, testimonios o reseñas generados, firma humana en texto generado sin revisión.
- La normativa cambia por país (p. ej., el AI Act de la UE exige informar cuando se interactúa con IA); si el proyecto opera en un mercado regulado, márcalo como pendiente legal.

Cuándo y cómo decirlo con naturalidad: [references/transparencia.md](references/transparencia.md).

## 6. Verificar

- **Prueba de sustitución**: cambia el nombre del producto por el de otro. Si el texto sigue valiendo, es genérico.
- **Lectura en voz alta**: si no lo dirías así a una persona frente a ti, reescribe.
- **Prueba de la persona cansada**: léelo como alguien con prisa o preocupado. ¿Sabe qué pasó y qué hacer?
- **Señales**: `node scripts/detectar-senales.mjs` sin ❌ y con los ⚠️ revisados uno a uno.
- **Honestidad**: ¿algún texto hace creer que habla una persona, o promete un acierto que la función no tiene?

Antes/después de referencia: [references/ejemplos.md](references/ejemplos.md).

## Errores comunes

| Error | Por qué falla | Corrección |
|---|---|---|
| Reescribir sin conocer al público | El texto queda "bonito" pero ajeno | Tarjeta de público primero |
| Cambiar palabras infladas por sinónimos | La estructura de plantilla sigue ahí | Reescribe la frase desde la situación del lector |
| Calidez en todo | Un error grave con tono alegre ofende | Tono por momento; sobrio cuando duele |
| Humor forzado | Envejece rápido y no viaja entre culturas | Solo si la voz lo tiene y el momento lo permite |
| Anunciar la IA en cada botón | Convierte una ayuda en un truco | Resultado primero; etiqueta solo donde importa |
| Ocultar la IA del todo | Rompe la confianza cuando se descubre y puede ser ilegal | Transparencia breve donde importa |
| Personaje humano falso | Engaño; la persona se siente manipulada | Asistente sin nombre humano o claramente automático |
| Textos largos para "sonar cercano" | La cercanía es atención, no cantidad | Lo mínimo que permite seguir |

## Diagnóstico rápido

| Pregunta | Si no | Acción |
|---|---|---|
| ¿Existe una tarjeta de público con estado emocional por momento? | Se escribe a ciegas | Constrúyela (sección 1) |
| ¿El texto habla de la situación de la persona y no del producto? | Se siente institucional | Reescribe desde lo que la persona vive |
| ¿Usa las palabras del público, no las del equipo? | Se siente ajeno | Sustituye jerga interna y técnica |
| ¿Está libre de señales de IA (script sin ❌, ⚠️ revisados)? | Suena a plantilla | Catálogo de señales y reescritura |
| ¿El tono cambia según el momento (error, vacío, éxito)? | Suena igual todo | Tabla de tono por momento |
| ¿Cada error dice qué pasó y qué hacer, sin culpar? | Frustra y abandona | Causa + salida en una o dos frases |
| ¿Las funciones con IA muestran resultado, no mecanismo? | Se sienten truco | Quita el "con IA" del primer plano |
| ¿La persona puede editar, deshacer o ignorar lo que propone la IA? | Se siente impuesto | Sugerencia editable y salida manual |
| ¿La seguridad del texto coincide con el acierto real de la IA? | Promete de más y decepciona | Confianza calibrada y fuente |
| ¿Es honesto: nadie cree hablar con una persona cuando no es así? | Engaño y riesgo legal | Transparencia breve (sección 5) |

## Lecturas

- *Nicely Said*, Nicole Fenton y Kate Kiefer Lee: escribir para la web con voz humana.
- *Strategic Writing for UX*, Torrey Podmajersky: voz, tono y patrones de microcopy.
- *Conversational Design*, Erika Hall: interfaces que conversan como personas.
- Microsoft, *Guidelines for Human-AI Interaction* (Amershi et al., CHI 2019): 18 pautas para funciones con IA.
- Google, *People + AI Guidebook*: confianza, explicación y manejo de errores en productos con IA.
- Mailchimp *Content Style Guide*: voz estable y tono por situación.
