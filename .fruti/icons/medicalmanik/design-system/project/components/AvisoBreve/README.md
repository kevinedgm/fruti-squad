# AvisoBreve

Aviso breve: confirma que algo se hizo, sin interrumpir.

- **Si se puede revertir, «Deshacer».** Si no se puede, se confirma antes con Dialogo. Nunca los dos.
- **Abajo al centro,** 6 segundos, o 10 si lleva «Deshacer». Espera mientras el cursor o el foco están encima.
- **Un error nunca va aquí,** porque desaparece antes de que alguien lo lea. Va junto a lo que falló.
- **Accesibilidad:** `role="status"`. La acción también se puede revertir desde el objeto, por si el aviso ya se fue.
- El consumidor provee: el texto en pasado («Cita guardada») y, si aplica, cómo deshacer.
