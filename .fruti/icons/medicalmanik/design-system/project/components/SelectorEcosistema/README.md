# SelectorEcosistema

Panel que abre «Todas las aplicaciones»: MedicalManik arriba y, debajo, las apps a las que la persona tiene acceso, con la actual marcada.

- Se abre bajo la barra, alineado a la derecha; 372 px de ancho; sombra `shadow-pop`. Cierra con Escape, clic fuera o al elegir una app; el foco vuelve al botón.
- **Primera fila:** sello y palabra MedicalManik con «Inicio y cuenta», sobre «manik-soft». Es la app principal; lleva al inicio.
- **Rejilla de 3 columnas:** sello a 48 px y nombre (sin «Manik»). La app actual lleva borde y texto en «manik», y `aria-current="page"`.
- Solo muestra las apps con acceso. Administración nunca aparece aquí para una clínica.
- Orden fijo en todo el sistema: Expediente, Agenda, Suscripciones y facturación, Farmacia, Impulsa, Grupos, Dental.
- El consumidor provee: la lista de apps con acceso y la app actual.
