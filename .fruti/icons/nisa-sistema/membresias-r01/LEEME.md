# Insignias de membresía · Nisa Nabani · r01 (propuesta 2026-12-31, sin aprobar)

`python3 gen.py <Poppins-Bold.ttf>` → `svg/`, `membresias.json`, `membresias.html`. Los números son trazos: no dependen de la fuente.

- Solo para bebidas alcohólicas. No se muestran en aguas, alimentos ni suelos.
- Hexágono = membresía. Metal = familia. El agave suma pencas: 2, 3, 5, 7, 9 y 11. Diamante lleva una gema en lugar de número.
- «Sin membresía» no lleva insignia, solo texto.
- `<familia>-<nivel>.svg` desde 48 px; `-chico` de 20 a 47 px, solo número; `-1tinta` para imprimir.
- Siempre con el nombre al lado: cobre, bronce y oro se confunden sin color.
- `membresias.json` trae rangos y descuentos dictados por el usuario (copia local de `clientes_membresia`), sin conteos de clientes.

Por confirmar: qué pasa arriba de 10,000 estudios.
