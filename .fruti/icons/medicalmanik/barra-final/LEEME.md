# Barra vigente del ecosistema (2026-12-29)

Sello de la app + MedicalManik | nombre de la app … aplicaciones, píldora de usuario. `python3 gen.py` → `barra.html`, con los sellos de `../final`.

| Medida | Computadora | Celular (≤680 px) | ≤340 px |
|---|---|---|---|
| Alto de la barra | 68 | 62 | 62 |
| Sello | 44 | 40 | 36 |
| Sello a texto | 8 | 10 | 8 |
| Raya | 14 a cada lado | no hay | no hay |
| Nombre de la app | Outfit 500, 22/28 | 20/28 | 18/28 |
| «Suscripciones y facturación» | una línea; en dos (17/20) desde 980 | dos, 16/19 | dos, 15/18 |

- **Separación pareja:** cada sello trae distinto aire a la derecha (1.6 a 13.5 %). `AIRE` en `plantilla.html` lo compensa para que el dibujo quede siempre a la misma distancia y la palabra no se mueva al cambiar de app. Si cambia un sello, hay que medirlo otra vez.
- **Jerarquía:** las mayúsculas de «MedicalManik» y del nombre miden igual y comparten línea base. La casa va en azul de marca; el nombre de la app, en tinta #141829 y peso 500.
- Hasta 780 px no se escribe «MedicalManik»: la M del sello lleva la marca y el botón conserva el nombre para lectores de pantalla.
- El sello y la palabra son un solo botón, que lleva al inicio de MedicalManik (en la demostración abre el selector).
- En el selector, MedicalManik conserva su sello con degradado.
Falta llevarla a `EncabezadoApp` del sistema de diseño y a las pantallas de Inicio. Personas de ejemplo. No probada en teléfono real.
