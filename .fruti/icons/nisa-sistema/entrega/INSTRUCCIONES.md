# Íconos de NisaNabani: instrucciones para desarrollo

Se cambian los íconos del menú lateral se agregan íconos a color para el inicio y las portadas, y se cambian las etiquetas de documentos en la tabla de muestras. No cambian rutas, permisos, nombres ni orden del menú.

Primero se cambia un solo módulo, **Aguas y alimentos**. El resto se cambia cuando la prueba salga bien.

## 1. Qué trae el paquete

| Carpeta o archivo | Para qué | Tamaño |
|---|---|---|
| `menu/sprite.svg` | Menú lateral: los 55 íconos de línea en un archivo | 20 px o más |
| `menu/svg/` | Los mismos, en archivos sueltos | 20 px o más |
| `modulos/` | Inicio y accesos: 11 íconos a color | 24 px o más |
| `secciones/` | Portada de cada módulo: 45 íconos a color | 24 px o más |
| `registros/` | Pantalla de registros: 6 íconos a color y en línea | 24 px color, 20 px línea |
| `documentos/` | Tabla de muestras: informe, enmienda y traducción, 3 íconos | 44 px; 36 px en celular |
| `estetica/` | Colores, letra, esquinas, sombras y piezas base, en `nisa.css` | |
| `estatus/` | Estatus de la muestra, 6 íconos de línea | 18 px |
| `membresias/` | Insignias de membresía | |
| `iconos.json` | Qué ícono le toca a cada módulo y sección | |
| `IconoMenu.vue` | Componente de ejemplo para el menú | |

Los archivos que terminan en `-1tinta.svg` son para imprimir en un solo color.

## 2. Cómo se asignan

`iconos.json` usa los mismos números que ya están en el HTML, en `data-modulo` y `data-seccion`:

```json
{
  "modulos": {
    "6": {
      "nombre": "Aguas y alimentos",
      "menu": "aguas-alimentos",
      "color": "modulos/aguas-alimentos.svg"
    }
  },
  "secciones": {
    "6-3": {
      "nombre": "Bitácoras de aguas",
      "menu": "bitacora-aguas",
      "color": "secciones/bitacora-aguas.svg"
    }
  }
}
```

`menu` es el nombre dentro de `sprite.svg`, con `nn-` antes. `color` es la ruta del archivo a color.

- **Usar siempre el número, no el nombre.** Hay nombres repetidos: «Recepción de muestras» es `3-9` y también `6-2`.
- **No deducir el módulo a partir del número de la sección.** «Muestras de hoy» es `3-7`, pero está en el módulo 11.
- Los módulos ocultos (5, 7 y 8) y sus secciones no tienen ícono nuevo.

## 3. Menú lateral

1. Copiar la carpeta `menu/` a los archivos públicos, por ejemplo en `/iconos/menu/`. Debe servirse desde el mismo dominio que la aplicación: el navegador no carga un `<use>` de otro dominio.
2. Reemplazar el `<i>` del ícono del módulo.

Antes:

```html
<i class="bx bx-water" aria-hidden="true"></i>
```

Después:

```html
<svg class="icono-menu" width="20" height="20" focusable="false" aria-hidden="true">
  <use href="/iconos/menu/sprite.svg#nn-aguas-alimentos"></use>
</svg>
```

3. Agregar el mismo bloque antes del nombre de cada sección, que hoy no lleva ícono.
4. Agregar este estilo:

```css
.icono-menu { width: 20px; height: 20px; flex: none; }
```

El ícono toma el color del texto. No hace falta una versión para la sección activa.

**Si el proyecto usa Vue 3**, `IconoMenu.vue` hace la búsqueda por número. Lo que va dentro se muestra cuando no hay ícono nuevo:

```html
<IconoMenu :id="modulo.id"><i class="bx bx-box" aria-hidden="true"></i></IconoMenu>
```

`modulo.id` es un ejemplo: usar el nombre real del campo.

**No quitar Boxicons.** Otras partes lo siguen usando, como el asa para arrastrar (`bx-grid-vertical`).

## 4. Íconos a color

Copiar `modulos/`, `secciones/` y `registros/` a `/iconos/`. Se usan como imagen:

```html
<img src="/iconos/modulos/aguas-alimentos.svg" width="56" height="56" alt="">
<span>Aguas y alimentos</span>
```

El `alt` va vacío porque el nombre está al lado; si se llena, el lector de pantalla lo dice dos veces.

## 5. Documentos de la muestra

En «Administrador de documentos», un ícono reemplaza a las dos etiquetas de cada celda (GENERADO y ENVIADO / NO ENVIADO). Se usan los mismos tres en Informe, Enmienda y Traducción.

| Situación | Se muestra | Archivo |
|---|---|---|
| No se solicitó | `---` | |
| Se solicitó y no se ha generado | Hoja punteada, fondo rojo ladrillo | `documentos/sin-generar.svg` |
| Se generó y no se ha enviado | Hoja con sobre tachado, fondo amarillo | `documentos/no-enviado.svg` |
| Se envió por correo | Hoja con sobre y palomita, sin fondo | `documentos/enviado.svg` |

Copiar `documentos/` a `/iconos/documentos/`. El fondo ya viene dentro del archivo.

```php
// $solicitado, $generado y $enviado: ejemplos; usar los datos reales del documento
function icono_documento($nombre, $solicitado, $generado, $enviado) {
    if (!$solicitado) return '<span title="No se solicitó">---</span>';
    if (!$generado)    { $archivo = 'sin-generar'; $texto = 'sin generar'; }
    elseif (!$enviado) { $archivo = 'no-enviado';  $texto = 'no se ha enviado'; }
    else               { $archivo = 'enviado';     $texto = 'ya se envió'; }
    $t = htmlspecialchars("$nombre: $texto");
    return '<img src="/iconos/documentos/' . $archivo . '.svg"'
         . ' width="44" height="44" alt="' . $t . '" title="' . $t . '">';
}
```

- **El informe siempre se solicita.** Su columna nunca muestra `---`: si no existe, va `sin-generar.svg`.
- **Enmienda y traducción necesitan saber si se solicitaron.** Sin ese dato, «no se solicitó» y «falta generarla» se verían igual.
- **Traducciones:** puede haber hasta tres. Va un ícono por cada una, en la misma celda y siempre en el mismo orden. El nombre lleva el idioma: «Traducción al inglés».
- **Aquí el `alt` sí se llena**, porque no hay texto al lado.
- Tamaño: 44 px. En celular, 36 px como mínimo.

## 6. Reglas

1. El nombre siempre acompaña al ícono, menos en los de documentos: ahí el nombre va en `alt` y `title`.
2. Si el menú se pliega y solo quedan íconos, cada botón necesita `aria-label` con el nombre y un texto visible al pasar el cursor o al llegar con el teclado.
3. No cambiar colores, proporciones ni grosor del trazo.
4. En el menú van los de línea. Los de color no se usan ahí.
5. No mezclar Boxicons y los nuevos dentro del menú cuando termine el cambio.

## 7. Estética

`estetica/ESTETICA.md` tiene la receta y todos los valores. `guia.html` los muestra dibujados y `ejemplo.html` es una pantalla armada solo con `nisa.css`.

1. Cargar las letras y `nisa.css` después de los estilos actuales.
2. Poner `class="nisa"` en el contenedor de una sola pantalla. Fuera de ahí no cambia nada.
3. Comparar con `ejemplo.html` a 1360 y a 390 px.
4. Si coincide, seguir pantalla por pantalla. Al final la clase pasa a `<body>`.

No copiar colores ni medidas a mano: usar las variables, por ejemplo `var(--nn-primary)`. Así un cambio se hace en un solo lugar.

## 8. Orden de trabajo

1. **Probar un módulo:** número 6 y sus secciones `6-2` a `6-7`.
2. **Prueba con dos personas del laboratorio:** pedirles que abran «Ficha de alimentos» y después «Bitácoras de alimentos».
3. Si ninguna abre la equivocada, cambiar los otros diez módulos. Si alguien duda, avisar antes de seguir: se ajustan esos dibujos.
4. Agregar los íconos a color al inicio y a las portadas.
5. Cambiar las etiquetas de documentos. No depende de los pasos anteriores: puede hacerse antes.

Para regresar al estado anterior basta con volver a poner los `<i class="bx …">`. En la tabla de muestras, con volver a poner las etiquetas. Conviene hacer cada paso en un cambio separado.

## 9. Se acepta cuando

- [ ] Los 11 módulos y las 51 secciones visibles muestran su ícono, según `iconos.json`.
- [ ] El ícono cambia de color junto con el texto en la sección activa y al pasar el cursor.
- [ ] El menú se ve bien en computadora y celular, y con el texto del navegador al 200 %.
- [ ] Con el teclado, el foco sigue visible en cada opción.
- [ ] El lector de pantalla dice cada nombre una sola vez.
- [ ] No aparecen errores 404 de `/iconos/` en la consola.
- [ ] La tabla de muestras distingue los cuatro casos: `---`, sin generar, no enviado y enviado.
- [ ] Una muestra con tres traducciones muestra tres íconos.
- [ ] Arrastrar módulos y secciones en «Administración del menú» sigue funcionando.

## 10. Por confirmar en el proyecto

Estas instrucciones se escribieron a partir del HTML de «Administración del menú», sin ver el código.

- **Vue 3:** parece usarse, por las marcas del HTML. Si no, sirve el ejemplo con `<svg>`.
- **PHP:** se supuso porque la tabla está en `documentos.php`. En otro lenguaje, usar la tabla de situaciones de la sección 5.
- **Dónde se guarda la clase `bx` de cada módulo:** si está en la base de datos, no borrarla. Se necesita para los módulos ocultos y para regresar.
- **Documentos:** se supone que toda muestra lleva informe. Falta confirmar que hoy se guarda si una enmienda o traducción se solicitó, y si ya se envió. De la tabla solo se vio una captura.
- **Menú lateral real:** aquí solo se vio la pantalla que lo administra; el HTML del menú puede ser distinto.

## Licencia

39 de los íconos del menú, y la base de la escoba en `registros/aseo-linea.svg`, son de Lucide (licencia ISC). Conservar `LICENCIA-LUCIDE.txt` junto a los archivos. Los demás son propios de Nisa Nabani.
