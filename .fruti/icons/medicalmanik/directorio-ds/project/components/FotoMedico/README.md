# FotoMedico

La cara del médico en la ficha y el perfil.

- **Con foto:** 3:4 vertical, `radius-foto`. Reglas de la sección Fotografía: mínimo 900 × 1200 px; servida en WebP a 176 × 234 en la ficha de celular (≤ 20 KB, el 70 % del uso) y a 480 × 640 en perfil y ficha amplia (≤ 120 KB), con `srcset`, luz natural, fondo liso, sin filtros ni retoque que cambie rasgos.
- **Sin foto: avatar** (decisión 2026-12-28, reemplaza la silueta gris): médica o médico con bata blanca y estetoscopio, sin rasgos, en azul #234899 sobre el cuadro de luz, mismo formato 3:4. Archivos en el grupo «Avatares».
- Cuál avatar: «Dra.» → mujer; «Dr.» → hombre; si el perfil no dice tratamiento ni sexo, el **neutro** (gorro quirúrgico). Nunca se adivina por el nombre.
- A 40 px o menos, `avatar-*-mini.svg`; en círculo, borde de 1 px rgba(35,67,156,.2) para que la bata no se pierda sobre blanco.
- El avatar es un respaldo, no un perfil: el panel del médico le sigue pidiendo su foto («Los pacientes eligen con más confianza cuando ven tu cara»).
- Texto alternativo: con foto «Dra. Lucía Herrera, dermatóloga»; sin foto «Sin foto: Dra. Lucía Herrera».
- El consumidor provee: URL de la foto o el tipo de avatar, nombre y especialidad.
