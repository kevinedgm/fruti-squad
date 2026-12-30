# Ecosistema Manik

El sistema compartido de las apps clínicas de MedicalManik: un mismo cuadro con la M, siete apps que se distinguen por el objeto que lo rodea, un inicio común y un selector para pasar de una app a otra. Una clínica u hospital entra una sola vez y elige a dónde ir.

Comparte con el directorio Manik el cian del pin y los fondos de luz en la marca, la portada, el inicio de sesión y el inicio del ecosistema. La letra es IBM Plex Sans en todo. Dentro de cada app manda la legibilidad clínica y el botón va en azul Manik.

## Arquitectura

- **MedicalManik** es la empresa y la aplicación principal. Su logotipo y su sello madre son **sólidos**: cuadro «manik» con la M. El degradado de marca queda solo como fondo de comunicación, nunca dentro del sello ni en las apps.
- **Productos**, siempre «<Producto> Manik»: Expediente (médicos), Agenda (asistentes), Farmacia (médicos con farmacia), Impulsa (prevención y marketing), Grupos (administradores de clínicas y hospitales) y Dental (consultorio dental). La excepción es **Suscripciones y facturación** (médicos: suscripciones, paquetes y facturas), que va sin «Manik»; antes se llamaba Compras Manik.
- **Ecosistema Manik** es el conjunto. Su emblema es el mosaico de seis cuadros azules, fijo aunque se sumen apps. En la barra, el selector se abre con «Todas las aplicaciones» (nueve cuadritos).
- **Flujo:** inicio de sesión único → **Inicio del ecosistema** (todas las apps; la persona elige) → la app. Desde cualquier app, el sello con la palabra MedicalManik lleva de vuelta al inicio.

## Administración Manik (interna, aprobada 2026-10-31)

- App del equipo MedicalManik: usuarios activos y configuración del sistema y de cada app. Sello: el cuadro dentro de un engrane, en azul y cian como los demás.
- **Solo la ven las cuentas de la empresa.** A diferencia de las apps sin acceso (apagadas con candado), para una clínica Administración no existe: no se muestra.
- En el inicio va en su propia fila, «Herramientas internas», con el chip «Solo equipo MedicalManik». El mosaico del ecosistema sigue de seis cuadros.
- El sello nunca sustituye al ícono de ajustes dentro de las apps (engrane de Lucide sin cuadro): el sello siempre lleva el cuadro con la M.
- Prototipo: `../../administracion-r1/`.

## Los sellos

El cuadro del logotipo se vuelve un objeto que dice qué hace la app. **El cuadro es MedicalManik; el objeto es la app.** Aprobados el 2026-12-30.

| App | Objeto | Para quién |
| --- | --- | --- |
| Expediente | carpeta | médicos |
| Agenda | calendario | asistentes |
| Suscripciones y facturación | carrito | médicos |
| Farmacia | frasco | médicos con farmacia |
| Impulsa | megáfono | prevención y marketing |
| Grupos | equipo | administradores de grupo |
| Dental | muela | consultorio dental |
| Administración (interna) | engrane | equipo MedicalManik |

- **El cuadro no cambia nunca:** «manik» con la M del logotipo, sin recortar, tapar ni deformar. El objeto va completo en «sello-objeto».
- **El nombre acompaña siempre al sello,** porque ningún color distingue a cada app.
- **Tamaños:** con la M desde 24 px; por debajo, `-chico`, sin la M.
- **Fondo oscuro:** `-blanco`, con el cuadro blanco, la M calada y el objeto en «sello-objeto-oscuro». **Una tinta:** `-1tinta`.
- Archivos: grupo de assets «Sellos» (cada app en color, `-blanco`, `-chico` y `-1tinta`; logotipo y sello madre) y «Ecosistema» (mosaico). Los de Suscripciones y facturación se llaman `compras*`.
- **Se retiran** los sellos con el rasgo en el borde del cuadro (pestaña, argollas, ticket, cruz, flecha, segunda tarjeta).

## Color

**Ninguna app tiene color propio.** Azul y cian son los mismos en todas:

| Papel | Token | Valor | Contraste |
| --- | --- | --- | --- |
| Cuadro de los sellos, acción principal, enlaces y foco | `manik` | #234899 | 8.54:1 con blanco |
| Objeto de los sellos | `sello-objeto` | #009BB0 | 3.33:1 con blanco |
| Objeto de los sellos sobre oscuro | `sello-objeto-oscuro` | #3ECEDD | 8.84:1 con #181C33 |

- **El cian del sello nunca es botón, estado ni texto pequeño.** La acción principal es azul Manik en todas las apps, y los estados (`exito`, `aviso`, `error`, `info`) son iguales en todas, siempre con icono y texto.
- **Por qué un solo color:** varios colores de producto se confundían con estados (verde con éxito, ocre con aviso) y no ayudaban a orientarse. El objeto y el nombre sí.
- **Tokens retirados (2026-12-30):** `app-<producto>`, `app-<producto>-soft` y `app-<producto>-ink`, de las siete apps. Quien los use: en el sello, el archivo nuevo; en fondos suaves, `manik-soft`; en texto, `manik` o `ink`.
- Neutros con un sesgo al azul: `canvas` #F5F7FB, `surface` blanco, `ink` #14213D (15.97:1), `muted` #4A5674 (7.31:1). `subtle` es solo gráfico.
- **Navegación clara.** El azul Manik no alcanza 3:1 sobre azul noche; por eso barras y menús van en `surface`. `noche` queda para planos oscuros puntuales.
- **Luz de marca, como el directorio Manik:** portada, inicio de sesión e inicio del ecosistema van sobre `bruma` (#F5FAFB) con dos halos, `luz-cian` (#D3F0F4) y `luz-calida` (#FFEFD2). Dentro de las apps, `canvas`.
- `cian` #009BB0 es el cian del pin de Manik: acento gráfico (3.33:1 con blanco), nunca texto pequeño ni fondo de texto.
- **Aviso en ámbar** (2026-12-30): `aviso` #B45309 (5.02:1 con blanco), `aviso-soft` #FFEDC7 y `on-aviso-soft` #7C3F00 (7.08:1). El ocre anterior (#A75F00) se veía apagado y no se distinguía como aviso.
- **Rojo relleno solo en la franja de alergias** y en el botón que confirma algo irreversible.
- Tema claro únicamente, como Manik Impulsa en producción.

## Tipografía

Vigente desde el 2026-12-30: **IBM Plex Sans** (Google Fonts, licencia abierta) en todo. La jerarquía sale del tamaño y del peso. Sustituye a Outfit y Lexend.

- **Pesos:** 300 grande solo en portada e inicio; 400 en texto; 500 en datos; 600 en títulos, etiquetas y botones.
- **La I, la l y el 1 no se confunden:** en un expediente eso evita leer mal una dosis o una clave.
- Cifras del mismo ancho (`font-variant-numeric: tabular-nums`) en tablas, dosis y signos.
- Piso de 13 px: nada clínico por debajo. En código, `rem`, para que crezca con la letra del teléfono.
- Carga: `family=IBM+Plex+Sans:wght@300;400;500;600;700`.
- El logotipo es siempre el vector original; no se escribe «MedicalManik» con esta letra.

## Espacio, forma y profundidad

- Espaciado 4 · 8 · 12 · 16 · 24 · 32 · 48 · 64. Radios 10 · 14 · 18 · 24 · píldora: la misma escala que Manik Impulsa en producción.
- Profundidad por borde y espacio; sombra solo para tarjetas al pasar el cursor (`shadow-hover`) y planos flotantes (`shadow-pop`).
- Controles de 44 px; barra superior de 68 px (62 en celular).

## Controles, formularios y diálogos (aprobado 2026-11-05)

Una sola familia para todas las apps: lo que cambia por app es el sello y el nombre; todo lo que se toca usa el azul Manik, 44 px, `radius-md` y el mismo foco. Rondas: `../../controles-r01/` y `../../formularios-r01/`.

- **Componentes:** Boton, Campo, Casilla, OpcionUnica, Interruptor, ControlSegmentado, ChipFiltro, Dialogo y el patrón Formulario.
- **Deshabilitado** (todas las piezas): «surface-soft», borde «line», texto «muted»; sin color de acción. Se dice por qué cerca del control.
- **Compacto** (`control-height-compact`, 36 px) solo en filas de tabla y barras de filtros.
- **Formularios:** una columna, orden de la tarea, grupos con título, ancho por dato, `form-max` 640 px, «(opcional)» en lo opcional, el botón principal nunca se deshabilita.
- **Contenedor por tamaño:** confirmación · diálogo hasta 6 campos · panel lateral de 7 a 12 · página.
- **Diálogos:** ver «Lo que aparece encima».

## App shell (vigente desde el 2026-12-30)

Una sola estructura en las ocho apps. Solo cambian el sello, el nombre, las secciones y el contenido. Fuente: `../../shell-r03/`.

- **Componentes:** EncabezadoApp, AppShell, BarraLateral, AppPequena y CabeceraPaciente.
- **¿Qué navegación?** Se cuentan destinos, no acciones: 2 o 3 → pestañas (AppPequena); 4 a 7 → barra lateral plana; módulos con submódulos → barra lateral por módulos. Dos niveles como máximo.
- **Barra lateral** de 264 px (riel de 72), submódulos desplegables sin icono colgando de una línea guía, la página actual en «manik-soft» con `aria-current`.
- **Pie** de 44 px dentro de la columna de contenido.
- **Tableta:** cajón con velo y búsqueda dentro de la página. **Celular:** además, barra compacta y tablas en filas.
- **Un solo logo por pantalla,** en la barra. En celular pasa al menú cuando este se abre.

## Lo que aparece encima (aprobado 2026-12-30)

Se elige por cuánto interrumpe. Mientras menos tape, mejor. Fuente: `../../overlays-r01/`.

- **De menos a más:** etiqueta, MenuAcciones, AvisoBreve, PanelLateral, BuscadorGeneral, Dialogo y confirmación.
- **Confirmar solo lo irreversible.** Lo demás se hace y AvisoBreve ofrece «Deshacer».
- **Nunca se pierde lo escrito:** tocar fuera no cierra un formulario, y cerrar con cambios pregunta antes.
- Entra en 240 ms y sale en 150. El foco vuelve al botón que lo abrió. En celular sube desde abajo.

## Mientras carga (aprobado 2026-12-30)

Se elige por cuánto dura la espera: nada (menos de 0.3 s), línea o aro (hasta 1 s), la forma de la pantalla (hasta 10 s), avance con «Cancelar» (más de 10 s).

- **Componentes:** Cargando y AperturaApp.
- Un solo loader a la vez, siempre con palabras, y nunca tapa toda la pantalla por una parte.
- Con «reducir movimiento», el aro gira más lento y lo demás se queda quieto.

## Iconografía

Lucide, trazo 2, retícula 24 (el mismo set de Impulsa). Un concepto, un icono; con texto al lado llevan `aria-hidden`. Estados: circle-check, triangle-alert, circle-x, info.

## IA (aprobado 2026-10-31)

Manual propio: **Manik IA** (`../../manik-ia/`), aislado de este manual; aquí solo el resumen.

La IA es una **función «IA»**, no un personaje ni un producto: los botones dicen verbo + «con IA». Prototipos: `../../ia-ronda-1/` a `../../ia-ronda-3/`.

- **Forma:** píldora azul noche (`ia` #0F1C3F, `ia-hover` #1B2B57) con el destello doble en cian claro (`ia-destello` #5FD3E2). La píldora la separa del botón primario (azul Manik, radio 14): la IA nunca es la acción principal de la vista. [tokens propuestos, aún no en `tokens.json`]
- **Todo lo que produce es borrador:** marca «Sugerido por IA», borde punteado; no entra al expediente sin confirmación del médico, completa o dato por dato; al aceptarse pierde la marca.
- **Cada dato muestra su origen** (frase del dictado o registro).
- **Movimiento con significado:** respira (halo, 1 vez) = invitación al pasar el cursor o con foco; orbita (bucle) = analizando datos («Analizando…»); traza (bucle) = redactando («Redactando…»); el destello del sello se traza una vez al llegar un resultado. Quieta en reposo; `prefers-reduced-motion` la apaga.

## Voz

Directa y clínica: el verbo dice lo que pasa («Guardar receta», «Surtir»). Los errores dicen el límite («Fuera de rango: máximo 100 mg al día»). Trato de usted o por título profesional en saludos («Buenos días, Dra. Laura»).

## Relación con Impulsa Manik (alineación aprobada 2026-11-05)

Impulsa Manik ya tenía su propio sistema en producción; compartía espacio, radios, sombras, estados e iconos. Se alinea en los tres puntos que faltaban:

1. **Tipografía:** de Ubuntu a Urbanist (títulos) + Atkinson Hyperlegible Next (interfaz y datos).
   **Vigente (2026-12-30):** IBM Plex Sans en todo.
2. **Acción:** de su violeta (#504CA1) a azul Manik en botones, enlaces, selección y foco. Desde el 2026-12-30 el violeta también sale de la identidad: el sello de Impulsa va en azul y cian, como todos.
3. **Lienzo:** de #F4F4F4 a `canvas` #F5F7FB (diferencia 1.03: no se ve).

Guía de migración para su equipo: `../../impulsa-migracion/` (valores, búsquedas, orden y comprobaciones; anterior al cambio de sellos: donde conserva el violeta, manda este documento). Los anchos que da esa guía se midieron con la letra anterior.

## Pendientes

- Confirmar la regla de una sola app (¿se salta el inicio?) y los textos de «sin acceso».
- Definir si Dental reemplaza a Expediente en los consultorios dentales o conviven.
- Los sellos y la barra no se han probado con personas ni en un teléfono real.
- Migrar Impulsa con su guía (lienzo → acción → tipografía → shell de app pequeña).
- Componentes por app (tablas, agenda) cuando se diseñe cada producto.
- Confirmar qué acciones de cada app son irreversibles; las demás usan «Deshacer».
- Confirmar el fondo de las apps, el consultorio activo y los menús de Suscripciones y facturación, Farmacia, Grupos, Dental y Administración.
- Definir qué ve la asistente en Agenda sobre las alergias.
- En celular, «atrás» debe cerrar lo que esté abierto encima; todavía no lo hace.
- El shell, los overlays y los loaders no se han probado en iPhone, Safari ni con lector de pantalla.
