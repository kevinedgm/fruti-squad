# Serie · la app
App de uso personal para registrar entrenos, peso y grasa.
- `src/` código · `python3 build.py` genera dos versiones del mismo código:
  - `claude/index.html`: app de Claude. Datos en la cuenta (`src/nube.js`), privados de cada persona, con copia en el teléfono. Requiere las capacidades `db`, `user`, `downloads` y `ui`.
  - `dist/`: web instalable (requiere HTTPS), con los datos solo en el teléfono.
- `node pruebas/claude.cjs` (cuenta simulada, cortes y dos aparatos), `node pruebas/uso.cjs` y `node pruebas/datos.cjs`: recorrido de una semana con reloj simulado; copias, datos dañados, sin internet y 3 anchos.
## Reglas
- Cada serie se guarda al instante. Un entreno abierto más de 12 horas se cierra solo; uno sin series no se guarda.
- Se compara con la sesión anterior de ese ejercicio: primero kilos y, si empatan, repeticiones. 0 kg = peso corporal.
- Meta: en la serie más pesada, si se llegó a la meta de repeticiones sube lo configurado; si no, una repetición más.
- Peso: promedio de los últimos 7 días naturales, con 3 datos o más. Grasa: solo se compara el mismo método.
- Progreso se mide desde el inicio del plan. Quitar ejercicios o rutinas no borra entrenos.
- Una copia restaurada se valida campo por campo antes de reemplazar.
## Límites
- En Claude, abrir la app requiere internet; ya abierta, sigue anotando sin señal y envía después.
- Los límites siguientes son de la versión web instalable:
- Borrar los datos del navegador o desinstalar borra todo: por eso existe «Descargar copia».
- En iPhone, Safari y la app instalada guardan por separado: instalar antes de empezar.
- Las tipografías vienen de Google Fonts y quedan guardadas tras la primera visita.
- Sin probar en teléfono real ni con lector de pantalla.
