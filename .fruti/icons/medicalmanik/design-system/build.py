# Ecosistema Manik · sistema de diseño (artifact Design System). Uso: python3 build.py → project/
# Reproduce TODO lo que está en línea; al final corre controles_formularios.py, shell_integracion.py y tipografia_integracion.py.
import json, os, datetime
# assets subidos al artifact: id y peso que devolvió la subida, con la huella del SVG de ../final/svg que se subió
_SUB = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets-subidos.json')))
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../final/svg/')
import barra_app as BA  # la barra aprobada, compartida con shell_integracion.py
# Las muestras llevan los sellos dentro (data URI) y no dependen de /_blob/: así nunca salen como imagen rota
# aunque el visor no alcance el almacén de archivos (2026-11-05). Los assets siguen subidos para el panel de assets.
import base64 as _b64
blob = lambda n: 'data:image/svg+xml;base64,' + _b64.b64encode(open(SRC + n, 'rb').read()).decode()

def lum(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]; c = [v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4 for v in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
cr = lambda a, b: round((max(lum(a), lum(b)) + .05) / (min(lum(a), lum(b)) + .05), 2)
def mix(a, b, t):
    a = [int(a[i:i+2], 16) for i in (1, 3, 5)]; b = [int(b[i:i+2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{round(x * (1 - t) + y * t):02X}' for x, y in zip(a, b))
INK = '#14213D'
def on(c, bg, need=4.5):  # oscurece hacia la tinta hasta cumplir el contraste
    t = 0
    while cr(c, bg) < need and t < 1: t += .05; c2 = mix(c, INK, t); c = c2 if cr(c2, bg) > cr(c, bg) else c
    return c

N = dict(canvas='#F5F7FB', surface='#FFFFFF', soft='#EEF1F7', pressed='#E4E9F2', ink=INK, muted='#4A5674', subtle='#7A849C', line='#E1E6F0', control='#858EA5', noche='#0F1C3F')
MANIK, CIAN = '#234899', '#009BB0'  # cian del pin de Manik (directorio)
PROD = [('expediente', 'Expediente', 'Médicos', 'Historia clínica, consultas, notas y recetas del paciente.'),
        ('agenda', 'Agenda', 'Asistentes', 'Citas, recordatorios y sala de espera.'),
        ('compras', 'Suscripciones y facturación', 'Médicos', 'Tus suscripciones, paquetes y facturas.'),
        ('farmacia', 'Farmacia', 'Médicos con farmacia', 'Surtir recetas, inventario y existencias.'),
        ('impulsa', 'Impulsa', 'Prevención y marketing', 'Campañas para atraer y recuperar pacientes.'),
        ('grupos', 'Grupos', 'Administradores de grupo', 'Médicos, consultorios y configuración del grupo.'),
        ('dental', 'Dental', 'Consultorio dental', 'Odontograma, tratamientos y pacientes.')]
ADM = ('administracion', 'Administración', 'Equipo MedicalManik', 'Interna.')
CIAN_OSCURO, OSCURO = '#3ECEDD', '#181C33'  # objeto del sello sobre fondo oscuro
MK = lambda k: '' if k == 'compras' else ' <span class="mut">Manik</span>'  # «Suscripciones y facturación» va sin «Manik»
EST = [('exito', '#15814B', 'Guardado, completado, surtido. Siempre con icono y texto.'), ('aviso', '#A75F00', 'Requiere atención: vence pronto, existencias bajas. Siempre con icono y texto.'),
       ('error', '#C33F4E', 'Falló o no se permite: dosis fuera de rango, alergia, pago rechazado. Siempre con icono y texto.'), ('info', '#3F7695', 'Información neutral o en proceso. Siempre con icono y texto.')]

os.makedirs('project/components', exist_ok=True); os.chdir('project')
def t(n, v, u): return {'name': n, 'value': v, 'usage': u}
col = [
 t('canvas', N['canvas'], 'Fondo de página de todas las apps y del inicio del ecosistema. Gris con un sesgo al azul Manik.'),
 t('surface', N['surface'], 'Tarjetas, tablas, paneles, barra superior y barra lateral (la navegación es clara: los sellos azules no se leen sobre azul noche).'),
 t('surface-soft', N['soft'], 'Agrupación, encabezados de tabla, hover neutro, campos de solo lectura.'),
 t('surface-pressed', N['pressed'], 'Presionado neutro.'),
 t('ink', N['ink'], f"Texto principal. {cr(N['ink'], N['surface'])}:1 sobre surface, {cr(N['ink'], N['canvas'])}:1 sobre canvas."),
 t('muted', N['muted'], f"Texto secundario, metadatos, encabezados de columna. {cr(N['muted'], N['surface'])}:1 / {cr(N['muted'], N['canvas'])}:1."),
 t('subtle', N['subtle'], f"SOLO NO-TEXTO: iconos decorativos y separadores gráficos ({cr(N['subtle'], N['surface'])}:1)."),
 t('line', N['line'], 'Divisores y bordes de tarjeta. Decorativo.'),
 t('line-control', N['control'], f"Borde de campos y controles sin relleno: {cr(N['control'], N['surface'])}:1 sobre surface, {cr(N['control'], N['canvas'])}:1 sobre canvas."),
 t('noche', N['noche'], 'Azul noche: planos oscuros puntuales (franja de confianza, piezas impresas, sellos `-blanco`). No es fondo de navegación, ni de portada ni de inicio de sesión: esos van en luz.'),
 t('manik', MANIK, f"Azul MedicalManik: logotipo, cuadro de todos los sellos, acción principal de TODAS las apps, enlaces y foco. Blanco encima {cr('#FFFFFF', MANIK)}:1."),
 t('manik-hover', mix(MANIK, INK, .3), 'Hover y presionado de manik.'),
 t('manik-soft', mix(MANIK, '#FFFFFF', .9), f"Selección, navegación activa, filtro activo; texto encima en manik ({cr(MANIK, mix(MANIK, '#FFFFFF', .9))}:1)."),
 t('on-manik', '#FFFFFF', 'Texto e iconos sobre manik.'),
 t('cian', CIAN, f"Cian de Manik, el mismo del pin del directorio. Acento gráfico: iconos sobre luz, detalles de portada. Nunca texto pequeño ni fondo de texto ({cr(CIAN, '#FFFFFF')}:1 con blanco). Es también el color del objeto de los sellos (`sello-objeto`)."),
 t('sello-objeto', '{cian}', f"El objeto que rodea al cuadro en los sellos de las ocho apps, sobre fondo claro ({cr(CIAN, '#FFFFFF')}:1). Uno solo para todas: ninguna app tiene color propio. Nunca botón, estado ni texto."),
 t('sello-objeto-oscuro', CIAN_OSCURO, f"El mismo objeto sobre fondo oscuro ({cr(CIAN_OSCURO, OSCURO)}:1 sobre #181C33). Ahí el cuadro va en blanco con la M calada: archivos `-blanco`."),
 t('bruma', '#F5FAFB', 'Fondo de portada, inicio de sesión e inicio del ecosistema, como el directorio Manik. Dentro de las apps manda «canvas».'),
 t('luz-cian', '#D3F0F4', f"Luz fría de marca: halo de fondo en portada, inicio de sesión e inicio del ecosistema, y círculo detrás de iconos. Texto encima en ink ({cr(INK, '#D3F0F4')}:1)."),
 t('luz-calida', '#FFEFD2', f"Luz cálida de marca, pareja de «luz-cian»: segundo halo y avisos amables. Texto encima en ink ({cr(INK, '#FFEFD2')}:1)."),
 t('focus', '{manik}', 'Anillo de foco de 2 px con 2 px de separación, en todas las apps.'),
]
for k, c, u in EST:
    s = mix(c, '#FFFFFF', .9); o = on(c, s)
    col += [t(k, c, f"{u} {cr(c, N['surface'])}:1 sobre surface."), t(f'{k}-soft', s, f'Fondo del estado {k}.'), t(f'on-{k}-soft', o, f'Texto sobre {k}-soft: {cr(o, s)}:1.')]

S_ = lambda n, fs, lh, fw, sample, usage, **k: dict(name=n, fontSize=fs, lineHeight=lh, fontWeight=fw, sample=sample, usage=usage, **k)
tokens = {'name': 'Ecosistema Manik', 'version': 2,
 'color': {'themes': [{'id': 'light', 'name': 'Claro'}], 'tokens': col},
 'type': {'fonts': [], 'families': {'display': '"Urbanist", "Segoe UI", system-ui, sans-serif', 'sans': '"Atkinson Hyperlegible Next", "Atkinson Hyperlegible", system-ui, -apple-system, "Segoe UI", sans-serif'},
  'groups': [
   {'name': 'Primaria · Urbanist', 'family': 'display', 'note': 'La letra del directorio Manik: marca, saludos y títulos, para que pacientes y clínicas vean la misma familia. 300 grande solo en portada e inicio; 600 en títulos y nombres de app. Nunca en párrafos, tablas ni valores clínicos.', 'styles': [
     S_('display', '40px', '44px', 300, 'Buenos días, Dra. Ramírez', 'Saludo del inicio del ecosistema y títulos de portada, ligero como en el directorio. Una por pantalla.', letterSpacing='-0.03em'),
     S_('title-1', '24px', '32px', 600, 'Expediente de Mariana Ruiz', 'Título de página.', letterSpacing='-0.01em'),
     S_('title-2', '18px', '26px', 600, 'Signos vitales', 'Título de tarjeta, panel y diálogo.'),
     S_('app-name', '16px', '24px', 600, 'Farmacia', 'Nombre del producto en tarjetas y selector: «Farmacia» en 600 y «Manik» en 400. En la barra, 22/28 en 500 y sin «Manik».')]},
   {'name': 'Secundaria · Atkinson Hyperlegible Next', 'family': 'sans', 'note': 'Toda la interfaz y todo dato clínico. Diseñada para distinguir I l 1 y 0 O: en dosis, folios y claves no hay confusión. Cifras tabulares (font-variant-numeric: tabular-nums) en tablas y valores.', 'styles': [
     S_('body', '16px', '24px', 400, 'Paciente con hipertensión controlada; continuar tratamiento.', 'Texto corrido, notas clínicas, descripciones.'),
     S_('body-sm', '14px', '20px', 400, 'Última consulta: 12 oct 2026 · Dr. L. Ortega', 'Texto en tablas y listas densas.'),
     S_('label', '14px', '20px', 600, 'Dosis', 'Etiquetas de campo, encabezados de columna, pestañas.'),
     S_('button', '15px', '20px', 600, 'Guardar receta', 'Botones.'),
     S_('dato', '16px', '24px', 500, 'Losartán 50 mg · 1 c/12 h', 'Valores clínicos en tablas y tarjetas: dosis, signos, claves. Con cifras tabulares.'),
     S_('dato-xl', '28px', '32px', 600, '120/80 mmHg', 'Valor protagonista de una tarjeta (presión, glucosa, existencias).'),
     S_('caption', '13px', '18px', 400, 'Editado hace 3 min por A. Pérez', 'Metadatos y ayudas. Piso del sistema: nada clínico por debajo de 13 px.'),
     S_('overline', '12px', '16px', 700, 'ALERGIAS', 'Etiqueta en mayúsculas sobre un dato.', letterSpacing='0.08em')]}]},
 'spacing': {'tokens': [t('space-1', '4px', 'Icono–texto.'), t('space-2', '8px', 'Dentro de controles y chips.'), t('space-3', '12px', 'Entre campos de un grupo.'), t('space-4', '16px', 'Padding de tarjeta compacta; gutter mínimo en móvil.'),
   t('space-6', '24px', 'Padding de tarjeta y panel.'), t('space-8', '32px', 'Entre secciones de una vista.'), t('space-12', '48px', 'Entre grupos grandes, preferido a separadores.'), t('space-16', '64px', 'Márgenes del inicio del ecosistema en escritorio.')]},
 'radius': {'tokens': [t('radius-sm', '10px', 'Chips cuadrados, campos pequeños.'), t('radius-md', '14px', 'Botones, campos.'), t('radius-lg', '18px', 'Tarjetas de app del inicio, menús, selector.'), t('radius-2xl', '24px', 'Tarjetas de contenido y diálogos.'), t('radius-pill', '999px', 'Estados, avatares.')]},
 'shadow': {'tokens': [t('shadow-card', '0 1px 2px rgba(20, 33, 61, 0.05), 0 5px 14px rgba(20, 33, 61, 0.05)', 'Tarjetas en reposo cuando no basta el borde.'),
   t('shadow-hover', '0 2px 4px rgba(20, 33, 61, 0.06), 0 8px 20px rgba(20, 33, 61, 0.08)', 'Tarjeta de app al pasar el cursor.'),
   t('shadow-pop', '0 2px 8px rgba(20, 33, 61, 0.08), 0 18px 44px rgba(20, 33, 61, 0.16)', 'Selector del ecosistema, menús y diálogos.')]},
 'layout': {'tokens': [t('control-height', '44px', 'Alto de botones y campos (también objetivo táctil).'), t('header-height', '68px', 'Barra superior de cada app en computadora; 62 px por debajo de 680.'), t('content-wide', '1440px', 'Ancho máximo de vistas de trabajo.'), t('content-reading', '72ch', 'Ancho de notas clínicas.')]}}
json.dump(tokens, open('tokens.json', 'w'), ensure_ascii=False, indent=1)
V = {x['name']: x['value'] for x in col}

FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Urbanist:wght@300..700&family=Atkinson+Hyperlegible+Next:wght@400;500;600;700&display=swap">'
BASE = '''html,body{margin:0}body{background:var(--canvas,#F5F7FB);color:var(--ink,#14213D);font:16px/24px var(--font-sans,"Atkinson Hyperlegible Next",system-ui,sans-serif);padding:16px}
.d{font-family:var(--font-display,"Urbanist",sans-serif)}.num{font-variant-numeric:tabular-nums}.mut{color:var(--muted,#4A5674)}
.row{display:flex;gap:12px;flex-wrap:wrap;align-items:center}
.btn{display:inline-flex;align-items:center;gap:8px;min-height:var(--control-height,44px);padding:0 18px;border-radius:var(--radius-md,14px);font:600 15px/20px var(--font-sans,"Atkinson Hyperlegible Next",sans-serif);border:1px solid transparent;cursor:pointer}
.btn:focus-visible,button:focus-visible,a:focus-visible{outline:2px solid var(--focus,#234899);outline-offset:2px}
.b1{background:var(--manik,#234899);color:var(--on-manik,#fff)}.b1:hover{background:var(--manik-hover,#1C3A79)}.b2{background:var(--surface,#fff);color:var(--manik,#234899);border-color:var(--line-control,#858EA5)}.b3{background:transparent;color:var(--manik,#234899)}.b4{background:var(--surface,#fff);color:var(--error,#C33F4E);border-color:var(--error,#C33F4E)}
.ico{width:18px;height:18px;flex:none;display:block}
.est{display:inline-flex;align-items:center;gap:6px;padding:3px 12px 3px 9px;border-radius:var(--radius-pill,999px);font:600 13px/18px var(--font-sans,sans-serif)}
.card{background:var(--surface,#fff);border:1px solid var(--line,#E1E6F0);border-radius:var(--radius-2xl,24px)}'''
def page(grp, h, body, css=''):
    return f'<!-- @dsCard group="{grp}" height={h} -->\n<!doctype html><html lang="es"><head><meta charset="utf-8">{FONTS}<style>{BASE}{css}</style></head><body>{body}</body></html>'
I = {'ok': '<path d="M5 12.5l4.5 4.5L19 7.5"/>', 'warn': '<path d="M12 3.5l9.5 16.5h-19z"/><path d="M12 10v4M12 17h.01"/>', 'bad': '<circle cx="12" cy="12" r="9"/><path d="M15 9l-6 6M9 9l6 6"/>',
     'info': '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>', 'search': '<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>', 'lock': '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
     'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>', 'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>', 'bell': '<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10 21h4"/>'}
ic = lambda k, c='currentColor': f'<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[k]}</svg>'
est = lambda k, ik, txt: f'<span class="est" style="background:var(--{k}-soft,{V[k+"-soft"]});color:var(--on-{k}-soft,{V["on-"+k+"-soft"]})">{ic(ik)}{txt}</span>'
img = lambda n, z, alt='': f'<img src="{blob(n)}" width="{z}" height="{z}" alt="{alt}" style="display:block;flex:none">'
TOP_CSS = BA.CSS + '''.bar{container-type:inline-size}.top{display:flex;align-items:center;gap:6px;height:var(--header-height,68px);padding:0 16px 0 10px;background:var(--surface,#fff);border:1px solid var(--line,#E1E6F0);border-radius:var(--radius-lg,18px)}
.sp{flex:1;min-width:0}.srch{display:flex;align-items:center;gap:8px;height:44px;border:1px solid var(--line-control,#858EA5);border-radius:var(--radius-md,14px);padding:0 12px;color:var(--muted,#4A5674);font-size:14px;line-height:18px;flex:0 1 250px;min-width:0;margin-left:16px;background:var(--surface,#fff)}.srch span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.ib{width:44px;height:44px;border:0;border-radius:12px;background:transparent;display:grid;place-items:center;flex:none;cursor:pointer;color:var(--manik,#234899)}.ib:hover,.ib[aria-expanded=true]{background:var(--manik-soft,#E9EDF5)}.ib .ico{width:22px;height:22px}
@container (max-width:900px){.srch{display:none}}@container (max-width:680px){.top{height:62px;padding:0 10px 0 4px;gap:2px}}@container (max-width:340px){.top{padding-right:6px;gap:0}}'''
def barra(k, busca='', quien=('Dra. Laura M.', 'Médica', 'dra'), abierto=False):
    return (f'<div class="bar"><div class="top"><button type="button" class="ib" aria-label="Menú">{ic("menu")}</button>{BA.marca(k)}' + (f'<span class="srch">{ic("search")}<span>{busca}</span></span>' if busca else '')
            + f'<span class="sp"></span><button type="button" class="ib" aria-label="Todas las aplicaciones" aria-expanded="{"true" if abierto else "false"}"{" aria-controls=sel" if abierto else ""}>{BA.CUADRITOS}</button>{BA.pildora(*quien)}</div></div>')
TILE_CSS = '''.tiles{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:4px}.tile{display:grid;justify-items:center;align-content:start;gap:8px;padding:12px 2px 10px;border-radius:12px;border:1px solid transparent;text-decoration:none;color:var(--ink,#14213D);font:400 14px/18px var(--font-sans,sans-serif);text-align:center}
.tile:hover{background:var(--canvas,#F5F7FB)}.tile.on{border-color:var(--manik,#234899);color:var(--manik,#234899);font-weight:500}'''
CUR = ' aria-current="page"'
tiles = lambda actual, z=48: ''.join(f'<a class="tile{" on" if n == actual else ""}" href="#{k}"{CUR if n == actual else ""}>{img(k + ".svg", z)}<span>{n}</span></a>' for k, n, *_ in PROD)
comps = {}
_fig = lambda k, n, suf='', z=72: f'<figure>{img(k + suf + ".svg", z, n)}<figcaption><b>{n}</b>{MK(k)}{"<small>Interna</small>" if k == "administracion" else ""}</figcaption></figure>'
TODOS = PROD + [ADM]
comps['SelloProducto'] = ('Marca', 288, f'<div class="fila">{"".join(_fig(k, n) for k, n, *_ in TODOS)}</div><div class="fila osc">{"".join(img(k + "-blanco.svg", 56, n) for k, n, *_ in TODOS)}</div>',
 '.fila{display:grid;grid-template-columns:repeat(auto-fit,minmax(104px,1fr));gap:20px 8px}figure{margin:0;display:grid;justify-items:center;align-content:start;gap:10px}figcaption{font:400 14px/19px var(--font-display,"Urbanist",sans-serif);text-align:center;max-width:112px}figcaption b{font-weight:600}small{display:block;font-size:13px;line-height:18px;color:var(--muted,#4A5674)}'
 '.osc{background:#181C33;border-radius:var(--radius-lg,18px);padding:20px 0;margin-top:20px;justify-items:center;grid-template-columns:repeat(auto-fit,minmax(76px,1fr))}',
 'Sello de cada app: el cuadro del logotipo se vuelve un objeto que dice qué hace la app. Aprobado el 2026-12-30.\n\n- **El cuadro es MedicalManik; el objeto es la app.** El cuadro va en «manik» con la M y no se recorta, tapa ni deforma. El objeto que lo rodea va completo en «sello-objeto»: carpeta (Expediente), calendario (Agenda), carrito (Suscripciones y facturación), frasco (Farmacia), megáfono (Impulsa), equipo (Grupos), muela (Dental) y engrane (Administración, interna).\n- **Ninguna app tiene color propio.** Todas comparten azul y cian: se distinguen por el objeto y el nombre, y por eso el nombre siempre está visible junto al sello (o, si no cabe, en su nombre accesible).\n- **Nombre:** producto en 600 y «Manik» en 400 y «muted». «Suscripciones y facturación» va sin «Manik»; sus archivos se llaman `compras*`.\n- **Tamaños:** con la M desde 24 px. Por debajo, `-chico`, que no lleva la M.\n- **Sobre fondo oscuro:** `-blanco`, con el cuadro blanco, la M calada y el objeto en «sello-objeto-oscuro». El azul sólido sobre «noche» queda en 1.95:1 y se pierde.\n- **A una tinta:** `-1tinta`, todo en `currentColor`.\n- El consumidor provee: la app y el tamaño. Archivos en el grupo de assets «Sellos».')
comps['EncabezadoApp'] = ('Navegación', 196, barra('farmacia', 'Buscar receta o producto') + '<div style="max-width:390px;margin-top:16px">' + barra('compras') + '</div>', TOP_CSS,
 'Barra superior que comparten todas las apps: menú, sello de la app con la palabra MedicalManik, una raya y el nombre de la app; a la derecha, todas las aplicaciones y la cuenta. Aprobada el 2026-12-29.\n\n- **Qué se lee:** de quién es (sello y MedicalManik, en «manik») y dónde estás (nombre de la app, en «ink» 500). El nombre va sin «Manik»: la palabra ya está al lado.\n- **El sello y la palabra son un solo botón** que lleva al inicio de MedicalManik.\n- **Todas las aplicaciones:** nueve cuadritos en «manik», justo antes de la cuenta. Abre SelectorEcosistema.\n- **Cuenta:** píldora con avatar, nombre y rol.\n- **Búsqueda y avisos** son opcionales de cada app, entre el nombre y las aplicaciones.\n\n| Medida | Computadora | Celular (≤ 680 px) | ≤ 340 px |\n| --- | --- | --- | --- |\n| Alto | 68 (`header-height`) | 62 | 62 |\n| Sello | 44 | 40 | 36 |\n| Nombre de la app | Outfit 500, 22/28 | 20/28 | 18/28 |\n| «Suscripciones y facturación» | una línea; en dos, 17/20, cuando falta espacio | dos, 16/19 | dos, 15/18 |\n\n- **Hasta 780 px** no se escribe «MedicalManik»: la M del sello lleva la marca. El nombre de la app se queda siempre, porque el color no distingue a una app de otra.\n- **Hasta 680 px** la cuenta queda solo con el avatar; su nombre pasa al menú.\n- **Separación pareja:** cada sello trae distinto aire a la derecha; se recorre a la derecha en esta parte de su lado para que la palabra no se mueva al cambiar de app: ' + ', '.join(f'{BA.NOMBRE[k]} {v}' for k, v in BA.AIRE.items()) + '.\n- El consumidor provee: la app, la persona con su rol, y si la app usa búsqueda o avisos.')
comps['SelectorEcosistema'] = ('Navegación', 556, barra('farmacia', abierto=True) + f'<div id="sel" class="pop" role="group" aria-label="Todas las aplicaciones"><a class="pr" href="#inicio">{img("medicalmanik.svg", 50)}<span><img src="{BA.PALABRA}" width="148" height="17" alt="MedicalManik" style="display:block"><small>Inicio y cuenta</small></span></a><nav class="tiles" aria-label="Apps del ecosistema">{tiles("Farmacia")}</nav></div>',
 TOP_CSS + TILE_CSS + '.pop{margin:8px 0 0 auto;box-sizing:border-box;width:min(372px,100%);background:var(--surface,#fff);border:1px solid var(--line,#E1E6F0);border-radius:var(--radius-lg,18px);box-shadow:var(--shadow-pop,0 18px 44px rgba(20,33,61,.16));padding:14px}.pr{display:flex;align-items:center;gap:12px;background:var(--manik-soft,#E9EDF5);border-radius:12px;padding:12px;margin-bottom:8px;text-decoration:none}.pr small{display:block;margin-top:6px;font-size:14px;line-height:19px;color:var(--muted,#4A5674)}',
 'Panel que abre «Todas las aplicaciones»: MedicalManik arriba y, debajo, las apps a las que la persona tiene acceso, con la actual marcada.\n\n- Se abre bajo la barra, alineado a la derecha; 372 px de ancho; sombra `shadow-pop`. Cierra con Escape, clic fuera o al elegir una app; el foco vuelve al botón.\n- **Primera fila:** sello y palabra MedicalManik con «Inicio y cuenta», sobre «manik-soft». Es la app principal; lleva al inicio.\n- **Rejilla de 3 columnas:** sello a 48 px y nombre (sin «Manik»). La app actual lleva borde y texto en «manik», y `aria-current="page"`.\n- Solo muestra las apps con acceso. Administración nunca aparece aquí para una clínica.\n- Orden fijo en todo el sistema: Expediente, Agenda, Suscripciones y facturación, Farmacia, Impulsa, Grupos, Dental.\n- El consumidor provee: la lista de apps con acceso y la app actual.')
cards = ''
DIS = ' aria-disabled="true"'
for i, (k, n, quien, desc) in enumerate(PROD):
    lock = k == 'grupos'
    cards += (f'<a class="app{" lock" if lock else ""}" href="#{k}"{DIS if lock else ""}><span class="ah">{img(k + ".svg", 52)}<span class="go">{ic("lock" if lock else "arrow")}</span></span>'
              f'<span class="an"><b>{n}</b>{"" if k == "compras" else " Manik"}</span><span class="aq">{quien}</span><span class="ad">{desc}</span>'
              + (f'<span class="al">Sin acceso · pídelo a tu administrador de grupo</span>' if lock else (f'<span class="al">Última vez: hoy, 09:40</span>' if i == 0 else '')) + '</a>')
comps['InicioEcosistema'] = ('Patrones', 684, f'<main class="home"><div class="hh"><div>{img("medicalmanik.svg", 40)}</div><div><p class="ov">ECOSISTEMA MANIK</p><h1 class="d">Buenos días, Dra. Laura</h1><p class="mut">¿A qué app quieres ir? Clínica Santa Lucía · Grupo Médico del Valle</p></div></div><div class="grid">{cards}</div></main>',
 '.home{display:grid;gap:24px;padding:24px;border-radius:var(--radius-2xl,24px);background:radial-gradient(ellipse 60% 70% at 0% 0%,var(--luz-cian,#D3F0F4),transparent 70%),radial-gradient(ellipse 50% 60% at 100% 0%,var(--luz-calida,#FFEFD2),transparent 70%),var(--bruma,#F5FAFB)}.hh{display:flex;gap:16px;align-items:center}.ov{margin:0;font:700 12px/16px var(--font-sans,sans-serif);letter-spacing:.08em;color:var(--muted,#4A5674)}h1{margin:2px 0;font-size:36px;line-height:40px;font-weight:300;letter-spacing:-.03em}.hh p.mut{margin:0;font-size:15px}'
 '.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px}.app{display:grid;gap:4px;align-content:start;padding:18px;border-radius:var(--radius-lg,18px);background:var(--surface,#fff);border:1px solid var(--line,#E1E6F0);text-decoration:none;color:var(--ink,#14213D);transition:box-shadow .15s,border-color .15s}'
 '.app:hover{box-shadow:var(--shadow-hover,0 8px 20px rgba(20,33,61,.08));border-color:var(--manik,#234899)}.ah{display:flex;justify-content:space-between;align-items:start;margin-bottom:8px}.go{color:var(--muted,#4A5674)}.an{font:18px/26px var(--font-display,"Urbanist",sans-serif);color:var(--muted,#4A5674)}.an b{font-weight:600;color:var(--ink,#14213D)}'
 '.aq{font:600 13px/18px var(--font-sans,sans-serif);color:var(--muted,#4A5674)}.ad{font-size:14px;line-height:20px;color:var(--ink,#14213D)}.al{margin-top:6px;font-size:13px;line-height:18px;color:var(--muted,#4A5674)}.lock{background:var(--surface-soft,#EEF1F7)}.lock img{filter:grayscale(1);opacity:.55}.lock .an b{color:var(--muted,#4A5674)}'
 '@media (prefers-reduced-motion:reduce){.app{transition:none}}',
 'La primera pantalla después de iniciar sesión: el ecosistema completo para que la persona elija a qué app ir.\n\n- Flujo: inicio de sesión único → Inicio del ecosistema → app elegida. Desde cualquier app se vuelve con el botón del ecosistema («Ir al inicio del ecosistema»).\n- Saludo en `display` (Urbanist 300) sobre «bruma» con los halos «luz-cian» y «luz-calida», como el directorio Manik, con el nombre y la clínica o grupo activo; «¿A qué app quieres ir?» como subtítulo.\n- Una tarjeta por app en el orden fijo: sello a 52 px, nombre «Producto Manik» («Suscripciones y facturación» va sin «Manik»), para quién es y qué hace en una línea. Al pasar el cursor, borde «manik» y `shadow-hover`, igual en todas: ninguna app tiene color propio.\n- **Administración** solo la ven las cuentas de la empresa, en su propia fila «Herramientas internas».\n- Apps sin acceso: visibles pero apagadas (sello en gris), con candado y «Sin acceso · pídelo a tu administrador de grupo»; `aria-disabled`. Así la persona sabe que existen y a quién pedirlas.\n- Si la persona solo tiene una app, el inicio se salta y entra directo (propuesta, por confirmar).\n- El consumidor provee: nombre y tratamiento, clínica o grupo activo, apps con y sin acceso, último uso.')
comps['Boton'] = ('Acciones', 92, '<button class="btn b1">Guardar receta</button><button class="btn b2">Agregar medicamento</button><button class="btn b3">Ver historial</button><button class="btn b4">Cancelar cita</button>', '',
 'Botón: la acción principal es azul Manik en TODAS las apps, sin importar en qué app estés.\n\n- `primario`: «manik» con «on-manik»; una por vista. `secundario`: «surface», borde «line-control», texto «manik». `terciario`: solo texto. `destructivo`: borde y texto «error», siempre con confirmación.\n- 44 px (`control-height`), radio `radius-md`, texto `button` (Atkinson 600). Foco: anillo «focus» 2 px.\n- El cian de los sellos nunca es botón. El mismo botón en todas las apps evita reaprender al cambiar de app.\n- El consumidor provee: verbo + objeto, estado de carga y `aria-disabled`.')
comps['Campo'] = ('Formularios', 200, f'<div class="f"><label for="m">Medicamento</label><input id="m" value="Losartán"><small class="mut">Nombre genérico o comercial.</small></div><div class="f"><label for="ds">Dosis</label><div class="in err"><input id="ds" class="num" value="500" aria-invalid="true" aria-describedby="e1"><span class="mut num">mg</span></div><small id="e1" class="er">{ic("bad")}Fuera de rango: máximo 100 mg al día.</small></div>',
 '.f{display:grid;gap:6px;min-width:220px;flex:1}label{font:600 14px/20px var(--font-sans,sans-serif)}input{height:44px;border:1px solid var(--line-control,#858EA5);border-radius:var(--radius-md,14px);padding:0 14px;font:16px var(--font-sans,sans-serif);color:var(--ink,#14213D);background:var(--surface,#fff)}input:focus{outline:2px solid var(--focus,#234899);outline-offset:1px}'
 '.in{display:flex;align-items:center;gap:8px;height:44px;border:1px solid var(--line-control,#858EA5);border-radius:var(--radius-md,14px);padding:0 14px;background:var(--surface,#fff)}.in input{border:0;height:auto;padding:0;width:100%;text-align:right;outline:0}.in.err{border:2px solid var(--error,#C33F4E)}small{font-size:13px;line-height:18px}.er{display:flex;gap:6px;align-items:center;color:var(--error,#C33F4E)}body{display:flex;gap:16px;flex-wrap:wrap}',
 'Campo de captura. Atkinson en todo el texto: distingue 1, l e I, y 0 y O.\n\n- 44 px, borde «line-control», radio `radius-md`, etiqueta `label` arriba y ayuda `caption` abajo.\n- Campos numéricos clínicos (dosis, peso, glucosa): cifras tabulares, alineados a la derecha, unidad fija como sufijo en «muted». La unidad la pone el sistema, no la persona.\n- Error: borde de 2 px en «error», icono y mensaje que dice el límite («máximo 100 mg al día»). Nunca solo color.\n- El consumidor provee: etiqueta, unidad, rango válido y mensaje, `id` y `aria-describedby`.')
comps['Estado'] = ('Retroalimentación', 92, est('exito', 'ok', 'Receta surtida') + est('aviso', 'warn', 'Existencias bajas') + est('error', 'bad', 'Alergia: penicilina') + est('info', 'info', 'En sala de espera'), 'body{display:flex;gap:10px;flex-wrap:wrap;align-items:center}',
 'Estado: icono + texto sobre el fondo suave del estado, iguales en todas las apps.\n\n- Éxito, aviso, error e información; texto `on-<estado>-soft` (≥4.5:1).\n- Nunca solo color: el icono y la palabra siempre acompañan.\n- Las alergias van siempre como error, en la cabecera del paciente.\n- El consumidor provee: el estado y el texto exacto.')
vit = [('PRESIÓN', '120/80', 'mmHg'), ('FREC. CARDIACA', '72', 'lpm'), ('GLUCOSA', '104', 'mg/dL'), ('PESO', '68.4', 'kg')]
comps['CabeceraPaciente'] = ('Datos', 250, f'<div class="card pc"><div class="pt"><span class="av2">MR</span><div><p class="d nmp">Mariana Ruiz Ortega</p><p class="mut sm num">42 años · F · Exp. <b class="id">MR-0107-II1</b> · Tipo O+</p></div><span class="sp"></span>{est("error", "bad", "Alergia: penicilina")}</div><div class="vs">' + ''.join(f'<div class="v"><span class="ov">{a}</span><span class="num vx">{b}</span><span class="mut sm">{u}</span></div>' for a, b, u in vit) + '</div></div>',
 '.pc{padding:20px;display:grid;gap:16px}.pt{display:flex;gap:14px;align-items:center;flex-wrap:wrap}.av2{width:48px;height:48px;border-radius:50%;background:var(--manik-soft,#E9EDF5);color:var(--manik,#234899);display:grid;place-items:center;font:600 16px var(--font-display,"Urbanist",sans-serif)}.nmp{margin:0;font-size:20px;line-height:28px;font-weight:600}.sm{margin:0;font-size:14px;line-height:20px}.id{font-weight:600;color:var(--ink,#14213D);letter-spacing:.02em}.sp{flex:1}'
 '.vs{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:12px}.v{display:grid;gap:2px;padding:12px 14px;border-radius:var(--radius-md,14px);background:var(--surface-soft,#EEF1F7)}.ov{font:700 12px/16px var(--font-sans,sans-serif);letter-spacing:.08em;color:var(--muted,#4A5674)}.vx{font:600 28px/32px var(--font-sans,sans-serif)}',
 'Cabecera del paciente en Expediente: quién es, su clave y lo que no puede pasarse por alto.\n\n- Nombre en Urbanist 600; edad, sexo, clave de expediente y tipo de sangre en `body-sm`. La clave en 600 con tracking 0.02em: Atkinson distingue I, l y 1 (MR-0107-II1).\n- Alergias siempre visibles como estado «error» con icono, a la derecha del nombre.\n- Signos en `dato-xl` (Atkinson 600, cifras tabulares) con la unidad aparte en «muted».\n- El consumidor provee: datos del paciente, alergias, últimos signos con fecha.')
import cita_calendario
cita_calendario.build('.', page)
for name, (grp, h, body, css, md) in comps.items():
    os.makedirs(f'components/{name}', exist_ok=True)
    open(f'components/{name}/preview.html', 'w').write(page(grp, h, body, css))
    if name == 'InicioEcosistema': md += "\n\n## Panel de usuario (r1, 2026-10-31, propuesta)\n\nEl inicio pasa a llamarse **panel de usuario** y suma, junto a las apps, «Tu perfil en Manik · directorio» (estado de visibilidad: visible, oculto, incompleto, en revisión; ver perfil público; editar) y «Tu cuenta». Ocultar el perfil pide confirmación. Prototipo: `../../../../panel-usuario-r1/`."
    open(f'components/{name}/README.md', 'w').write(f'# {name}\n\n{md}\n')

# Portada
os.makedirs('components/Cover', exist_ok=True)
seals = ''.join(img(k + '.svg', 64) for k, *_ in PROD)
open('components/Cover/preview.html', 'w').write(f'''<!-- @dsCard height=288 -->
<!doctype html><html lang="es"><head><meta charset="utf-8">{FONTS}<style>
html,body{{margin:0;height:100%}}body{{background:radial-gradient(ellipse 55% 80% at 100% 0%,var(--luz-cian,#D3F0F4),transparent 70%),radial-gradient(ellipse 45% 70% at 0% 100%,var(--luz-calida,#FFEFD2),transparent 70%),var(--bruma,#F5FAFB);color:var(--ink,#14213D);font-family:var(--font-sans,"Atkinson Hyperlegible Next",sans-serif);overflow:hidden}}
.c{{position:relative;height:288px;padding:28px 32px;box-sizing:border-box;display:grid;align-content:space-between}}
.top{{display:flex;align-items:center;gap:12px}}.top span{{font:600 15px/20px var(--font-display,"Urbanist",sans-serif);color:var(--muted,#4A5674);letter-spacing:.02em}}
h1{{margin:0;font:300 52px/54px var(--font-display,"Urbanist",sans-serif);letter-spacing:-.035em}}h1 span{{font-weight:600}}
.s{{display:flex;gap:12px;flex-wrap:wrap;align-items:end}}.s img{{filter:drop-shadow(0 6px 14px rgba(20,33,61,.10))}}
p{{margin:0;color:var(--muted,#4A5674);font-size:15px;line-height:22px;max-width:520px}}
</style></head><body><div class="c"><div class="top"><img src="{blob("medicalmanik-logotipo.svg")}" height="34" alt="MedicalManik" style="display:block"></div><div style="display:grid;gap:10px"><h1>Ecosistema <span>Manik</span></h1><p>Un mismo cuadro con la M y siete apps alrededor: el objeto dice cuál es. Urbanist para la marca, como el directorio Manik; Atkinson Hyperlegible Next para cada dato.</p></div><div class="s">{seals}</div></div></body></html>''')

README = f'''# Ecosistema Manik

El sistema compartido de las apps clínicas de MedicalManik: un mismo cuadro con la M, siete apps que se distinguen por el objeto que lo rodea, un inicio común y un selector para pasar de una app a otra. Una clínica u hospital entra una sola vez y elige a dónde ir.

Comparte la identidad del directorio Manik (Urbanist, cian del pin y fondos de luz) en la marca, la portada, el inicio de sesión, el inicio del ecosistema y los títulos. Dentro de cada app manda la legibilidad clínica: Atkinson en interfaz y datos, y el botón en azul Manik.

## Arquitectura

- **MedicalManik** es la empresa y la aplicación principal. Su logotipo y su sello madre son **sólidos**: cuadro «manik» con la M. El degradado de marca queda solo como fondo de comunicación, nunca dentro del sello ni en las apps.
- **Productos**, siempre «<Producto> Manik»: Expediente (médicos), Agenda (asistentes), Farmacia (médicos con farmacia), Impulsa (prevención y marketing), Grupos (administradores de clínicas y hospitales) y Dental (consultorio dental). La excepción es **Suscripciones y facturación** (médicos: suscripciones, paquetes y facturas), que va sin «Manik»; antes se llamaba Compras Manik.
- **Ecosistema Manik** es el conjunto. Su emblema es el mosaico de seis cuadros azules, fijo aunque se sumen apps. En la barra, el selector se abre con «Todas las aplicaciones» (nueve cuadritos).
- **Flujo:** inicio de sesión único → **Inicio del ecosistema** (todas las apps; la persona elige) → la app. Desde cualquier app, el sello con la palabra MedicalManik lleva de vuelta al inicio.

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
| Cuadro de los sellos, acción principal, enlaces y foco | `manik` | {MANIK} | {cr(MANIK, '#FFFFFF')}:1 con blanco |
| Objeto de los sellos | `sello-objeto` | {CIAN} | {cr(CIAN, '#FFFFFF')}:1 con blanco |
| Objeto de los sellos sobre oscuro | `sello-objeto-oscuro` | {CIAN_OSCURO} | {cr(CIAN_OSCURO, OSCURO)}:1 con {OSCURO} |

- **El cian del sello nunca es botón, estado ni texto pequeño.** La acción principal es azul Manik en todas las apps, y los estados (`exito`, `aviso`, `error`, `info`) son iguales en todas, siempre con icono y texto.
- **Por qué un solo color:** varios colores de producto se confundían con estados (verde con éxito, ocre con aviso) y no ayudaban a orientarse. El objeto y el nombre sí.
- **Tokens retirados (2026-12-30):** `app-<producto>`, `app-<producto>-soft` y `app-<producto>-ink`, de las siete apps. Quien los use: en el sello, el archivo nuevo; en fondos suaves, `manik-soft`; en texto, `manik` o `ink`.
- Neutros con un sesgo al azul: `canvas` {N['canvas']}, `surface` blanco, `ink` {N['ink']} ({cr(N['ink'], '#FFFFFF')}:1), `muted` {N['muted']} ({cr(N['muted'], '#FFFFFF')}:1). `subtle` es solo gráfico.
- **Navegación clara.** El azul Manik no alcanza 3:1 sobre azul noche; por eso barras y menús van en `surface`. `noche` queda para planos oscuros puntuales.
- **Luz de marca, como el directorio Manik:** portada, inicio de sesión e inicio del ecosistema van sobre `bruma` (#F5FAFB) con dos halos, `luz-cian` (#D3F0F4) y `luz-calida` (#FFEFD2). Dentro de las apps, `canvas`.
- `cian` {CIAN} es el cian del pin de Manik: acento gráfico ({cr(CIAN, '#FFFFFF')}:1 con blanco), nunca texto pequeño ni fondo de texto.
- Tema claro únicamente, como Manik Impulsa en producción.

## Tipografía

- **Primaria · Urbanist** (Google Fonts): la letra del directorio Manik, así pacientes y clínicas ven la misma familia. Marca, saludos y títulos: 300 grande en portada e inicio; 600 en títulos y nombres de app. Nunca en párrafos, tablas ni datos clínicos.
- **Secundaria · Atkinson Hyperlegible Next** (Google Fonts): toda la interfaz y todo dato. La diseñó el Braille Institute para que cada letra se distinga: 1, l e I; 0 y O; rn y m. En un expediente eso evita leer mal una dosis o una clave.
- Cifras tabulares (`font-variant-numeric: tabular-nums`) en tablas, dosis y signos.
- Piso de 13 px: nada clínico por debajo.
- Carga: `family=Urbanist:wght@300..700&family=Atkinson+Hyperlegible+Next:wght@400;500;600;700`.

## Espacio, forma y profundidad

- Espaciado 4 · 8 · 12 · 16 · 24 · 32 · 48 · 64. Radios 10 · 14 · 18 · 24 · píldora: la misma escala que Manik Impulsa en producción.
- Profundidad por borde y espacio; sombra solo para tarjetas al pasar el cursor (`shadow-hover`) y planos flotantes (`shadow-pop`).
- Controles de 44 px; barra superior de 68 px (62 en celular).

## Iconografía

Lucide, trazo 2, retícula 24 (el mismo set de Impulsa). Un concepto, un icono; con texto al lado llevan `aria-hidden`. Estados: circle-check, triangle-alert, circle-x, info.

## Voz

Directa y clínica: el verbo dice lo que pasa («Guardar receta», «Surtir»). Los errores dicen el límite («Fuera de rango: máximo 100 mg al día»). Trato de usted o por título profesional en saludos («Buenos días, Dra. Laura»).

## Relación con Impulsa Manik (alineación aprobada 2026-11-05)

Impulsa Manik ya tenía su propio sistema en producción; compartía espacio, radios, sombras, estados e iconos. Se alinea en los tres puntos que faltaban:

1. **Tipografía:** de Ubuntu a Urbanist (títulos) + Atkinson Hyperlegible Next (interfaz y datos).
2. **Acción:** de su violeta (#504CA1) a azul Manik en botones, enlaces, selección y foco. Desde el 2026-12-30 el violeta también sale de la identidad: el sello de Impulsa va en azul y cian, como todos.
3. **Lienzo:** de #F4F4F4 a `canvas` #F5F7FB (diferencia 1.03: no se ve).

Guía de migración para su equipo: `../../impulsa-migracion/` (valores, búsquedas, orden y comprobaciones; anterior al cambio de sellos: donde conserva el violeta, manda este documento). Medido: el texto corrido no cambia de ancho; botones +12–18 % y títulos +5–16 %.

## Pendientes

- Confirmar la regla de una sola app (¿se salta el inicio?) y los textos de «sin acceso».
- Definir si Dental reemplaza a Expediente en los consultorios dentales o conviven.
- Los sellos y la barra no se han probado con personas ni en un teléfono real.
- Migrar Impulsa con su guía (lienzo → acción → tipografía → shell de app pequeña).
- Componentes por app (tablas, formularios largos, agenda) cuando se diseñe cada producto.
'''
ADMIN = "## Administración Manik (interna, aprobada 2026-10-31)\n\n- App del equipo MedicalManik: usuarios activos y configuración del sistema y de cada app. Sello: el cuadro dentro de un engrane, en azul y cian como los demás.\n- **Solo la ven las cuentas de la empresa.** A diferencia de las apps sin acceso (apagadas con candado), para una clínica Administración no existe: no se muestra.\n- En el inicio va en su propia fila, «Herramientas internas», con el chip «Solo equipo MedicalManik». El mosaico del ecosistema sigue de seis cuadros.\n- El sello nunca sustituye al ícono de ajustes dentro de las apps (engrane de Lucide sin cuadro): el sello siempre lleva el cuadro con la M.\n- Prototipo: `../../administracion-r1/`.\n\n"
IA = "## IA (aprobado 2026-10-31)\n\nManual propio: **Manik IA** (`../../manik-ia/`), aislado de este manual; aquí solo el resumen.\n\nLa IA es una **función «IA»**, no un personaje ni un producto: los botones dicen verbo + «con IA». Prototipos: `../../ia-ronda-1/` a `../../ia-ronda-3/`.\n\n- **Forma:** píldora azul noche (`ia` #0F1C3F, `ia-hover` #1B2B57) con el destello doble en cian claro (`ia-destello` #5FD3E2). La píldora la separa del botón primario (azul Manik, radio 14): la IA nunca es la acción principal de la vista. [tokens propuestos, aún no en `tokens.json`]\n- **Todo lo que produce es borrador:** marca «Sugerido por IA», borde punteado; no entra al expediente sin confirmación del médico, completa o dato por dato; al aceptarse pierde la marca.\n- **Cada dato muestra su origen** (frase del dictado o registro).\n- **Movimiento con significado:** respira (halo, 1 vez) = invitación al pasar el cursor o con foco; orbita (bucle) = analizando datos («Analizando…»); traza (bucle) = redactando («Redactando…»); el destello del sello se traza una vez al llegar un resultado. Quieta en reposo; `prefers-reduced-motion` la apaga.\n\n"
README = README.replace('## Los sellos', ADMIN + '## Los sellos', 1)
README = README.replace('## Voz', IA + '## Voz', 1)
open('README.md', 'w').write(README)

files = {}
order_s = ['medicalmanik-logotipo.svg', 'medicalmanik-logotipo-blanco.svg', 'medicalmanik-logotipo-1tinta.svg', 'medicalmanik.svg', 'medicalmanik-1tinta.svg'] + [k + v + '.svg' for v in ('', '-blanco', '-chico', '-1tinta') for k, *_ in TODOS]
order_e = ['ecosistema.svg', 'ecosistema-1tinta.svg']
import hashlib
for n in order_s + order_e:
    assert hashlib.sha256(open(SRC + n, 'rb').read()).hexdigest() == _SUB[n]['sha256'], f'{n} cambió: súbelo otra vez y actualiza assets-subidos.json'
    files[n] = {'name': n, 'blob': _SUB[n]['id'], 'size': _SUB[n]['size'], 'type': 'image/svg+xml'}
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
_creado = json.load(open('design-system.json')).get('createdOnFiles', {'v': 1, 'at': now}) if os.path.exists('design-system.json') else {'v': 1, 'at': now}
json.dump({'v': 3, 'layout': 'files', 'createdOnFiles': _creado, 'title': 'Ecosistema Manik', 'namespace': 'EcosistemaManik', 'libraries': [], 'sections': {},
  'groups': ['Sellos', 'Ecosistema'],
  'assetGroups': {'Sellos': {'name': 'Sellos', 'tile': 'm', 'order': order_s, 'files': {n: files[n] for n in order_s}},
                  'Ecosistema': {'name': 'Ecosistema', 'tile': 's', 'order': order_e, 'files': {n: files[n] for n in order_e}}},
  'blobs': {}, 'docs': {'readme': 'project/README.md', 'sections': []},
  'lastChange': {'at': now, 'by': 'Kevin', 'via': 'Claude Code', 'note': 'Adopta la identidad del directorio Manik en marca y títulos: Urbanist, cian del pin y fondos de luz; dentro de las apps siguen Atkinson y el botón azul Manik.'}},
 open('design-system.json', 'w'), indent=2, ensure_ascii=False)
os.makedirs('assets/Sellos', exist_ok=True); os.makedirs('assets/Ecosistema', exist_ok=True)
open('assets/Sellos/README.md', 'w').write('# Sellos\n\nLogotipo y sello madre MedicalManik (sólidos) y los ocho sellos de app: cuadro azul con la M y objeto en cian, con fondo transparente.\n\n- `<app>.svg`: desde 24 px sobre fondo claro.\n- `<app>-blanco.svg`: sobre fondo oscuro.\n- `<app>-chico.svg`: por debajo de 24 px, sin la M.\n- `<app>-1tinta.svg`: una tinta (`currentColor`).\n\n`compras*` es Suscripciones y facturación. `administracion*` es interna. El azul y el cian no se cambian por app.\n')
open('assets/Ecosistema/README.md', 'w').write('# Ecosistema\n\nMosaico del Ecosistema Manik, retícula 24: emblema del conjunto. En azul Manik y a una tinta (`currentColor`). Siempre seis cuadros, aunque se sumen apps. En la barra, el selector se abre con los nueve cuadritos de EncabezadoApp.\n')
print('ok', sorted(os.listdir('components')))
# Pasos aprobados después (controles, formularios, diálogos y app shell, 2026-11-05): se corren aquí para que
# «python3 build.py» reproduzca todo el sistema publicado. Cada paso es idempotente y escribe sobre project/.
import runpy
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for _paso in ('controles_formularios.py', 'shell_integracion.py', 'controles_formularios.py', 'tipografia_integracion.py'):  # el último repite controles con los tokens del shell ya presentes
    runpy.run_path(_paso, run_name='__main__')
_j = json.load(open('project/design-system.json'))
_j['lastChange'] = {'at': now, 'by': 'Kevin', 'via': 'Claude Code', 'note': 'Sellos nuevos en azul y cian para las ocho apps, logotipo sólido, barra y selector aprobados, Dental, Suscripciones y facturación (antes Compras), CitaCalendario con sus ocho indicadores. Se retiran los colores por producto.'}
json.dump(_j, open('project/design-system.json', 'w'), indent=2, ensure_ascii=False)
runpy.run_path('apps_integracion.py', run_name='__main__')  # siempre el último: letra, ámbar, alergias, shell r03, overlays y loaders (2026-12-30)
