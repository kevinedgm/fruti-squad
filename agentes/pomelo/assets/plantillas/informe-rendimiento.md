# Informe de rendimiento · <artefacto> · <fecha>

## Entorno
navegador/versión · SO · dispositivo · Hz · DPR · viewport · CPU throttling · build · nº ejecuciones (+ calentamiento)

## Escenarios y resultados
| Escenario | Métrica | Base (mediana / p95) | Nueva (mediana / p95) | Presupuesto | Estado |
|---|---|---|---|---|---|
| | frame time | | | ≤ 16,67 ms | medido / estimado / no verificado |
| | long tasks > 50 ms | | | 0 | |
| | heap tras N ciclos | | | = base | |

## Diagnóstico
coste dominante (categoría) · evidencia (traza, captura, números) · causa raíz

## Cambios y justificación
cambio → mecanismo → efecto medido

## Compromisos
calidad visual vs consumo; lo que se degradó y en qué condiciones

## No verificado
afirmaciones sin medición y cómo verificarlas

## Datos crudos
`.fruti/perf/<artefacto>/*.json`
