# Especificación técnica · <componente>

| Campo | Valor |
|---|---|
| Propósito | |
| Estados | default · abriendo · abierto · cerrando · interrumpido · destruido (+ los del contrato) |
| Instancias simultáneas esperadas | |
| Dispositivos / navegadores objetivo | |
| Target (framework, lenguaje, estilos) | del perfil |
| Tecnología elegida y por qué | HTML+CSS / WAAPI / rAF / Canvas / WebGL / WebGPU (ADR si no es HTML+CSS) |
| Movimiento | propiedades animadas · mecanismo · tokens `motion.*` · política de movimiento reducido |

## Coste estimado por fase
| Fase | Main Thread | Etapas (style/layout/paint/composite) | Recursos creados |
|---|---|---|---|
| init | | | |
| abrir | | | |
| por frame | | | |
| cerrar | | | |
| destroy | | | libera: |

## Ciclo de vida
init · update · interrupción (qué pasa si se abre mientras cierra) · destroy (idempotente; recursos liberados)

## Accesibilidad y degradación
foco · teclado · anuncios · reduced motion · sin aceleración/APIs nuevas

## Criterios de aceptación medibles
presupuestos aplicables y escenario de medición
