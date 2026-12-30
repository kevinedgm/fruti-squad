# EncabezadoApp

Barra superior que comparten todas las apps: menú, sello de la app con la palabra MedicalManik, una raya y el nombre de la app; a la derecha, todas las aplicaciones y la cuenta. Aprobada el 2026-12-29.

- **Qué se lee:** de quién es (sello y MedicalManik, en «manik») y dónde estás (nombre de la app, en «ink» 500). El nombre va sin «Manik»: la palabra ya está al lado.
- **El sello y la palabra son un solo botón** que lleva al inicio de MedicalManik.
- **Todas las aplicaciones:** nueve cuadritos en «manik», justo antes de la cuenta. Abre SelectorEcosistema.
- **Cuenta:** píldora con avatar, nombre y rol.
- **Búsqueda y avisos** son opcionales de cada app, entre el nombre y las aplicaciones. La búsqueda es un botón que abre BuscadorGeneral.

| Medida | Computadora | Celular (≤ 680 px) | ≤ 340 px |
| --- | --- | --- | --- |
| Alto | 68 (`header-height`) | 62 | 62 |
| Sello | 44 | 40 | 36 |
| Nombre de la app | IBM Plex Sans 500, 22/28 | 20/28 | 18/28 |
| «Suscripciones y facturación» | una línea; en dos, 17/20, cuando falta espacio | dos, 16/19 | dos, 15/18 |

- **Hasta 780 px** no se escribe «MedicalManik»: la M del sello lleva la marca. El nombre de la app se queda siempre, porque el color no distingue a una app de otra.
- **Hasta 680 px** la cuenta queda solo con el avatar; su nombre pasa al menú.
- **Separación pareja:** cada sello trae distinto aire a la derecha; se recorre a la derecha en esta parte de su lado para que la palabra no se mueva al cambiar de app: Expediente 0.105, Agenda 0.135, Suscripciones y facturación 0.046, Farmacia 0.135, Impulsa 0.021, Grupos 0.026, Dental 0.016.
- El consumidor provee: la app, la persona con su rol, y si la app usa búsqueda o avisos.

- **Menú:** en las apps con barra lateral, el botón de menú solo aparece por debajo de `bp-cajon` y abre el cajón (`aria-expanded`, `aria-controls`). En las apps pequeñas no hay menú: sus secciones son pestañas.
- **Búsqueda por debajo de `bp-cajon`:** baja a la página, encima del área de trabajo, para que en la barra quepa el nombre de la app.
