# Auditoría contra las HIG de Apple (2026-12-30)

Alcance: estilos de `guia.html` y shell r03 en celular (390 y 360 px). Las apps son web: se toma el criterio de las HIG, no la apariencia de iOS (`agentes/kiwi/references/hig-web-pwa.md`).
Método: medición con Playwright en Chromium y lectura del CSS. La skill `ios-hig-design` no existe en esta sesión. Sin probar en un iPhone, en Safari ni con VoiceOver.
Fuentes: https://developer.apple.com/design/human-interface-guidelines/accessibility y /buttons.

| Tema | Resultado | Evidencia | Arreglo |
| --- | --- | --- | --- |
| Área segura (muesca y barra de inicio) | No cumple | Ni `viewport-fit` ni `env(safe-area-inset-*)`. El aviso breve va a 24 px del borde y la hoja del diálogo irá pegada abajo. Afecta sobre todo si se instala como app. | Sumar el área segura a barra, aviso y hoja. |
| Tamaño de letra de la persona | No cumple | Todo en px: con la letra del navegador al doble, un botón sigue en 15 px. El zoom sí funciona. | Pasar la escala a `rem`. |
| Más contraste | No cumple | Sin `prefers-contrast`; bordes de campo en 3.05:1. | Bordes y texto secundario en `ink` cuando se pide. |
| Área táctil 44 x 44 | Parcial | A 390 px, la barra cumple. Submenús 40 de alto; enlaces del pie 24. A 360 px, tres botones de la barra miden 38 de ancho. | Submenús a 44; ampliar el área del pie sin cambiar lo visible. |
| Respuesta al tocar | Parcial | Hay estilo de presionado, pero el de cursor (`:hover`) no está limitado a pantallas con cursor y puede quedarse pegado al tocar. | Envolver en `@media (hover:hover)`. |
| Volver | Falta la regla | La guía no dice que «atrás» cierre menú o diálogo antes de salir. El prototipo no usa historial. | Escribir la regla. |
| Navegación en celular | A revisar | Todo el menú queda detrás de un botón. Las HIG prefieren los destinos principales a la vista. | Probar barra inferior con las 3 o 4 secciones más usadas. |
| Modo oscuro | Desviación declarada | El sistema es de tema claro únicamente. | Ninguno, salvo que se cambie esa decisión. |
| Letra mínima (11 pt) | Cumple | Mínimo 11 px, en contadores. El piso propio de 13 sí se rompe ahí. | Contadores a 13. |
| Campos | Cumple | 16 px: Safari no amplía la página al enfocar. | |
| Contraste de texto | Cumple | Mínimo 4.57:1. | |
| Menos movimiento | Cumple | `prefers-reduced-motion` respetado. | |
| Acciones destructivas | Cumple | Confirmación con pregunta, consecuencia y «Cancelar». | |
| Color acompañado | Cumple | Icono y palabra en todos los estados. | |

## Corregido (2026-12-30), en la guía y el shell r03
Área segura, letra en `rem`, más contraste, área táctil y `:hover`. Comprobado con letra al 100 y 130 % a 320, 360, 390 y 1360 px, y al 200 % a 390 y 1360 px, sin desbordes. El área segura se probó simulando 47 y 34 px, no en un iPhone. A 320 px los iconos de la barra miden 40 de ancho.
Siguen abiertos: regla de «atrás», navegación principal en celular y contadores bajo 13 px.
