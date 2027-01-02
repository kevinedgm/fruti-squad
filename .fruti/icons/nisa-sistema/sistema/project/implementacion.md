# Implementación: guía para la sesión que actualiza el sistema real

Objetivo: que el sistema real de NisaNabani se vea y se comporte como este sistema de diseño, pantalla por pantalla, sin cambiar lo que hace. El diseño está aprobado desde el 31 de diciembre de 2026: se aplica, no se rediseña.

## Qué leer, en orden

1. Este documento.
2. `project/estetica.md`: reglas y todas las medidas.
3. `project/components/<Nombre>/README.md` de la pieza que toque. Su `preview.html` es una muestra que funciona: de ahí salen la estructura y el comportamiento.
4. `project/valores.md` para pantallas con resultados.

Los archivos se leen de este artifact con la lista de archivos y la lectura por ruta. No hace falta leer todo al inicio.

## Obtener los archivos

`project/entrega/paquete.json` trae en texto los íconos, `nisa.css`, `nisa.js`, la pantalla de ejemplo y las instrucciones de íconos. Pesa casi 500 KB: **pedirlo como archivo guardado en disco** (en la lectura de archivos, con `paths` y no con `path`), no como texto en la conversación. Si no se puede, pedir al usuario el archivo `iconos-nisanabani.zip`, que trae lo mismo. Después, extraerlo en una carpeta nueva, fuera del código:

```bash
python3 - paquete.json nisa-entrega <<'PY'
import json, pathlib, sys
salida = pathlib.Path(sys.argv[2]).resolve()
for ruta, texto in json.load(open(sys.argv[1], encoding="utf-8")).items():
    f = (salida / ruta).resolve()
    assert f.is_relative_to(salida), ruta
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(texto, encoding="utf-8")
PY
```

`INSTRUCCIONES.md` explica dónde va cada ícono. `estetica/ejemplo.html` es una pantalla armada solo con `nisa.css`.

**Cambio del 1 de enero de 2027:** el header de las ventanas ahora lleva solo placa, título y folio, con el azul difuminado. Si ya se bajó un paquete anterior, sustituir `nisa.css` y `nisa.js`, y cambiar la estructura de las ventanas según «Ventanas» en `estetica.md`.

**Cambio del 2 de enero de 2027:** los mensajes (éxito, confirmación, advertencia, error, información) tienen su propio diálogo, `DialogoMensaje`, con la clase `nn-mensaje`. Las confirmaciones dejan de usar la ventana con header rojo. Hay que sustituir `nisa.css`; las siete señales están en `estetica/senales/`.

## Antes de cambiar código

1. Averiguar con qué está hecho el sistema: lenguaje, plantillas, estilos actuales y cómo se compila. No darlo por hecho: lo que aquí aparece en PHP o Vue es ejemplo.
2. Encontrar los archivos compartidos: marco de página, menú, header, botones, campos, tablas y ventanas.
3. Buscar si ya existen variables `--nn-` o clases `nn-`. Si chocan, decirlo antes de seguir.
4. Entregar un plan corto: qué archivo corresponde a cada pieza y qué riesgo tiene. Esperar el visto bueno del usuario.

## Orden de trabajo

| Paso | Qué se hace | Termina cuando |
|---|---|---|
| 1 | Cargar letras y `nisa.css` al final de los estilos | Ninguna pantalla cambió |
| 2 | Bitácoras de bebidas con `class="nisa"` en su contenedor | Coincide con `ModuloBitacoras` y el usuario la aprueba |
| 3 | Formularios de bitácora y sus ventanas | Coinciden con `Bitacora` y `Ventanas` |
| 4 | Menú, header y barra fija para todo el sistema | Coinciden con `AppShell` |
| 5 | Tabla de muestras: `DocumentosMuestra`, `EstatusMuestra`, `PagoPrioridad` | Se distinguen todos los casos |
| 6 | Las demás pantallas, una por una | Cada una pasa la revisión de abajo |
| 7 | Mover `class="nisa"` a `<body>` y retirar estilos que nadie use | Nada cambió de aspecto |

Un cambio por pantalla, en su propia rama o commit, para poder regresar.

## Qué pieza usar

| En el sistema | Componente |
|---|---|
| Marco, menú, encabezado | `AppShell`, `MenuLateral`, `HeaderPagina`, `BarraFija`, `PlacaIcono` |
| Entradas a módulos y secciones | `TarjetaAcceso`, `IconosColor`, `IconosMenu` |
| Botones y campos | `Boton`, `Campo` |
| Listas y resultados | `TablaResultados`, `ResultadoAnalisis`, `IdMuestra` |
| Estados | `EstatusMuestra`, `PagoPrioridad`, `DocumentosMuestra`, `InsigniaMembresia` |
| Ventanas, menús, avisos y esperas | `Ventanas`, `Carga` |
| Éxito, confirmación, advertencia y error | `DialogoMensaje` |
| Bitácoras y comparación con la norma | `ModuloBitacoras`, `Bitacora`, `EvaluacionNorma` |

## Lo que no se toca

- Rutas, permisos, nombres de campos, consultas, cálculos ni textos legales.
- `name`, `id` y atributos `data-` que use el código actual.
- El logo: va el archivo oficial donde las muestras tienen el recuadro «Logo».
- Los datos de las muestras son inventados. No copiar folios, personas ni resultados.

Si falta una medida o una pieza, preguntar. No inventar colores ni tamaños: usar las variables `--nn-`.

## Reglas del laboratorio sin confirmar

Las muestras las incluyen para que funcionen, pero son supuestos. **No programarlas sin preguntar; si el sistema ya las resuelve, manda el sistema.**

- Repetibilidad de metanol y otros: se supuso que 7 % y 5 % son solo para furfural, y 12, 5 y 3 % para los demás.
- Repetibilidad de alcohol: mayor menos menor.
- Estar fuera de criterio impide terminar la captura.
- Regresar o reabrir una bitácora pide motivo, y reabrir borra las dos firmas.
- El % de alcohol de la segunda bitácora viene de la primera.
- Si se compara con la norma el valor completo o el redondeado, y cómo se trata «ND».
- Ésteres aparece en el título de la bitácora actual, pero no en su tabla.
- Extracto seco, plomo y arsénico: sus formularios no están diseñados.
- Si el sistema guarda que una enmienda o traducción fue solicitada.

Confirmado por el usuario: un resultado igual al límite cumple, y `---` significa «no se solicitó».

## Revisión de cada pantalla

- [ ] Comparada con su componente a 1360, 1000 y 390 px de ancho, sin desplazamiento horizontal de la página.
- [ ] Guardar, buscar, filtrar e imprimir funcionan igual que antes.
- [ ] Se recorre con teclado, el foco se ve y Esc cierra las ventanas.
- [ ] Contraste mínimo de 4.5:1 en texto y 3:1 en bordes de campos e íconos.
- [ ] Vacío, cargando, error y textos largos se ven bien.
- [ ] Con «reducir movimiento» nada se anima.
- [ ] Las pantallas que aún no cambian se ven igual que antes.

Decir qué se probó y qué no.
