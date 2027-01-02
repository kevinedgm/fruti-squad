# Serie · la app
App instalable (PWA) de uso personal. Sin cuentas ni servidor: los datos viven en el teléfono (`localStorage`, clave `serie.v1`).
- `src/` código · `python3 build.py` genera `dist/`, **la única carpeta que se publica** (requiere HTTPS).
- `node pruebas/uso.cjs` y `node pruebas/datos.cjs`: recorrido de una semana con reloj simulado; copias, datos dañados, sin internet y 3 anchos.
## Reglas
- Cada serie se guarda al instante. Un entreno abierto más de 12 horas se cierra solo; uno sin series no se guarda.
- Se compara con la sesión anterior de ese ejercicio: primero kilos y, si empatan, repeticiones. 0 kg = peso corporal.
- Meta: en la serie más pesada, si se llegó a la meta de repeticiones sube lo configurado; si no, una repetición más.
- Peso: promedio de los últimos 7 días naturales, con 3 datos o más. Grasa: solo se compara el mismo método.
- Progreso se mide desde el inicio del plan. Quitar ejercicios o rutinas no borra entrenos.
- Una copia restaurada se valida campo por campo antes de reemplazar.
## Límites
- Borrar los datos del navegador o desinstalar borra todo: por eso existe «Descargar copia».
- En iPhone, Safari y la app instalada guardan por separado: instalar antes de empezar.
- Las tipografías vienen de Google Fonts y quedan guardadas tras la primera visita.
- Sin probar en teléfono real ni con lector de pantalla.
