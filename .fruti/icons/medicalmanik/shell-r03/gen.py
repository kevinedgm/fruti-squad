# App shell de las ocho apps · r03. python3 gen.py → shell.html
import os, re, json, sys
D = os.path.dirname(os.path.abspath(__file__)); M = D + '/../'; sys.path[:0] = [D, M + 'design-system']
sys.dont_write_bytecode = True
sys.path.insert(1, M + 'overlays-r01'); import barra_app as BA, ajustes as AJ, piezas as PZ, casos as CA; from apps import APPS, QUIEN, PACIENTES
BA.NOMBRE['administracion'] = 'Administración'; BA.AIRE['administracion'] = .015
src = open(M + 'design-system/project/components/AppShell/preview.html').read()
I = json.loads(re.search(r'\bI=(\{.*?\});\n', src, re.S)[1]); I['stop'] = '<path d="M12 16h.01"/><path d="M12 8v4"/><path d="M15.312 2a2 2 0 0 1 1.414.586l4.688 4.688A2 2 0 0 1 22 8.688v6.624a2 2 0 0 1-.586 1.414l-4.688 4.688a2 2 0 0 1-1.414.586H8.688a2 2 0 0 1-1.414-.586l-4.688-4.688A2 2 0 0 1 2 15.312V8.688a2 2 0 0 1 .586-1.414l4.688-4.688A2 2 0 0 1 8.688 2z"/>'; I['yo'] = '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>'; I['salir'] = '<path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4M16 17l5-5-5-5M21 12H9"/>'
PZ.I.update(I); I.update(PZ.I)
u = lambda n: BA.uri(f'final/svg/{n}.svg')
B = {k: BA.marca(k) for k in APPS}; B['administracion'] = B['administracion'].replace('class="ba-id', 'class="ba-id adm')
for k, a in APPS.items(): a['n'] = BA.NOMBRE[k]
Q = {}
for k, (n, rol, av, apps, perfil) in QUIEN.items():
    BA.AVATAR[k] = BA.uri(av); Q[k] = dict(n=n, rol=rol, av=BA.AVATAR[k], apps=apps, perfil=perfil, pill=BA.pildora(n, rol, k))
datos = f"const PC={json.dumps(PACIENTES, ensure_ascii=False)},A={json.dumps(APPS, ensure_ascii=False)},Q={json.dumps(Q, ensure_ascii=False)},B={json.dumps(B, ensure_ascii=False)},I={json.dumps(I)},SE={json.dumps({k: u(k) for k in [*APPS, 'medicalmanik']})},PAL={json.dumps(BA.PALABRA)},CU={json.dumps(BA.CUADRITOS)};\n"
def flota(k, a):
    c, r = CA.CASOS[k], []; d = CA.LLEGADA if k == 'agenda' else c['dlg']
    for f in a['filas']:
        men, ed, con = CA.fila(k, f); corto = k == 'farmacia'
        r.append(dict(men=men, ed=PZ.formulario('ov', ed, 'Surtir' if corto else 'Guardar', '' if corto else 'lat'), con=PZ.pregunta('ov', con, rol='role="alertdialog"') if con else ''))
    return dict(cta=PZ.formulario('ov', d, PZ.verbo(d[0])), filas=r, abre=PZ.ape(k, 'x'), grupo=c['grupo'], entrada=PZ.formulario('ov', c['lat'], 'Guardar', 'lat') if k == 'farmacia' else '')
datos += f"const FL={json.dumps({k: flota(k, a) for k, a in APPS.items()}, ensure_ascii=False)},ESQ={json.dumps(PZ.esq)},DESC={json.dumps(PZ.marco('desc', '¿Descartar los cambios?', '', '<p>Se perderá lo que escribiste.</p>', PZ.btn('b3', 'Seguir editando', 'data-cierra autofocus') + PZ.btn('b5', 'Sí, descartar', 'data-descarta'), 'chico', 'role=alertdialog'), ensure_ascii=False)},TEC={json.dumps(PZ.TEC, ensure_ascii=False)};\n"
def seg(nom, attr, ops, cls=''):
    return f'<div class="seg {cls}" role="radiogroup" aria-label="{nom}">' + ''.join(f'<button type="button" role="radio" data-{attr}="{k}" aria-checked="{str(i == 0).lower()}" tabindex="{0 if i == 0 else -1}">{t}</button>' for i, (k, t) in enumerate(ops)) + '</div>'
ap8 = ''.join(f'<button type="button" role="radio" data-app="{k}" aria-checked="{str(i == 0).lower()}" tabindex="{0 if i == 0 else -1}"><img src="{u(k)}" alt="">{a["n"]}</button>' for i, (k, a) in enumerate(APPS.items()))
im = lambda n, w, h=None: f'<img src="{u(n)}" width="{w}" height="{h or w}" alt="">'
USOS = [
 ('', BA.marca('expediente', False), 'Barra en computadora', 'Sello de la app, MedicalManik y el nombre de la app. Dice de quién es y dónde estás. Es el único lugar de la pantalla con logo.'),
 ('', im('expediente', 40) + '<span class="ba-id" style="font-size:20px">Expediente</span>', 'Barra y menú en celular', 'Sello y nombre de la app. MedicalManik no se escribe porque la M del sello ya lleva la marca.'),
 ('', im('medicalmanik-logotipo', 234, 40), 'Inicio de sesión, correos y documentos', 'Logotipo completo de MedicalManik, sin sello de app: todavía no estás dentro de ninguna.'),
 ('', im('expediente-chico', 16) + im('agenda-chico', 16) + im('farmacia-chico', 16) + im('dental-chico', 16), 'Pestaña del navegador y tamaños menores de 24 px', 'Versión chica, sin la M. A ese tamaño la M se empasta.'),
 (' osc', im('expediente-blanco', 44) + im('medicalmanik-logotipo-blanco', 210, 36), 'Sobre fondo oscuro', 'Cuadro blanco y objeto cian claro. No se usa en la barra: la navegación siempre es blanca.'),
 ('', im('expediente-1tinta', 44) + im('medicalmanik-logotipo-1tinta', 210, 36), 'Impresión a una tinta', 'Recetas, sellos de goma y fax.')]
usos = ''.join(f'<div class="uso"><div class="v{c}">{v}</div><div><h3>{t}</h3><p>{p}</p></div></div>' for c, v, t, p in USOS)
def men(k, a):
    n = len(a['nav']); tipo = f'{n} pestañas, sin barra lateral' if n < 4 else ('Barra lateral con submenús' if any(x[3] for x in a['nav']) else f'Barra lateral, {n} secciones')
    est = 'aprobado' if k in ('expediente', 'agenda', 'impulsa') else 'por confirmar'
    return f'<div class="men"><h3>{im(k, 36)}{a["n"]}</h3><p>{tipo} · {est}</p><ul>' + ''.join(f'<li>{x[1]}' + (f'<small>{", ".join(s[0] for s in x[3])}</small>' if x[3] else '') + '</li>' for x in a['nav']) + '</ul></div>'
html = f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>App shell de las ocho apps · MedicalManik</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{AJ.GF}&display=swap"><style>{AJ.css("".join(open(D + f"/{c}.css").read() for c in ("base", "shell", "ajustes", "../overlays-r01/flotantes", "marco")))}</style></head><body><main class="pag">
<header><h1>Una sola estructura para las ocho apps</h1><p>La barra, el menú, los paneles y el pie son iguales en todas. Solo cambian el sello, el nombre, las secciones y el contenido. Todo lo de abajo se puede tocar: en Expediente, Farmacia y Dental, abre un paciente para ver sus alergias. Prueba también el botón principal, los tres puntos de cada fila y la búsqueda.</p></header>
<section aria-label="Demostración"><div class="mandos"><div class="apps8" role="radiogroup" aria-label="App">{ap8}</div>
<div class="segs">{seg("Ancho de pantalla", "ancho", [("esc", "Computadora"), ("tab", "Tableta"), ("cel", "Celular")], "solo-ancho")}{seg("Estado del contenido", "modo", [("normal", "Con datos"), ("abre", "Abriendo"), ("carga", "Cargando"), ("vacio", "Vacío"), ("corte", "Sin conexión")])}</div></div>
<div class="sh-marco" id="marco" data-ancho="esc"><div class="sh" id="sh"></div><div class="lin sh-lin" id="lin" hidden></div><div class="sh-cop" id="cop" role="status"></div></div><div class="dice" id="dice" role="status"></div></section>
<section><h2>Qué logo va en cada lugar</h2><p>Regla corta: un solo logo por pantalla, y vive en la barra.</p><div class="usos">{usos}</div>
<ul class="no"><li>No se repite el logo en la barra lateral, el pie ni el título de la página.</li><li>No se cambia el color del sello para distinguir una app: la distinguen el objeto y el nombre.</li><li>El sello no se usa como botón de acción ni como icono de una sección.</li></ul></section>
<section><h2>El menú de cada app</h2><p>Con dos o tres secciones se usan pestañas. Con cuatro o más, barra lateral. Los que dicen «por confirmar» son mi propuesta.</p><div class="mens">{"".join(men(k, a) for k, a in APPS.items())}</div></section>
</main><script>{datos}{open(D + "/shell.js").read()}
{open(D + "/flotar.js").read()}</script></body></html>'''
html = AJ.letra(html); open(D + '/shell.html', 'w').write(html); print(len(html))
