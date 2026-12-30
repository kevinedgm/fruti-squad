# Lleva al sistema público lo aprobado para las apps el 2026-12-30: IBM Plex Sans, aviso ámbar, franja de alergias,
# app shell r03, overlays y loaders. Último paso de build.py. Usa el código de ../shell-r03 y ../overlays-r01, no copias.
import os, re, json, glob, sys, runpy
D = os.path.dirname(os.path.abspath(__file__)); M = D + '/../'; P = D + '/project'; C = P + '/components'
sys.dont_write_bytecode = True; sys.path[:0] = [M + 'shell-r03', M + 'overlays-r01', D]
G = runpy.run_path(M + 'shell-r03/gen.py'); AJ, PZ, CA, BA, I, APPS = (G[k] for k in ('AJ', 'PZ', 'CA', 'BA', 'I', 'APPS'))
ico, btn = PZ.ico, PZ.btn
lee = lambda f: open(f).read()
def cambia(s, *pares):
    for a, b in pares: assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
    return s
def seccion(s, titulo, cuerpo):   # sustituye una sección ## completa
    r, n = re.subn(rf'## {re.escape(titulo)}[^\n]*\n.*?(?=\n## |\Z)', lambda m: cuerpo.strip() + '\n', s, count=1, flags=re.S); assert n == 1, titulo; return r
def lum(h): return sum(k * ((c / 12.92) if c <= .04045 else ((c + .055) / 1.055) ** 2.4) for k, c in zip((.2126, .7152, .0722), (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))))
def con(a, b): a, b = sorted((lum(a), lum(b)), reverse=True); return f'{(a + .05) / (b + .05):.2f}:1'

# 1. Tokens
T = json.load(open(P + '/tokens.json')); av, avs, on = (AJ.TOKENS[k] for k in ('aviso', 'aviso-soft', 'on-aviso-soft'))
for x in T['color']['tokens']:
    n = x['name']
    if n == 'aviso': x.update(value=av, usage=f'Requiere atención: vence pronto, existencias bajas. Ámbar. Siempre con icono y texto. {con(av, "#FFFFFF")} sobre surface.')
    if n == 'aviso-soft': x.update(value=avs, usage='Fondo del estado aviso y de «Alergias sin registrar».')
    if n == 'on-aviso-soft': x.update(value=on, usage=f'Texto sobre aviso-soft: {con(on, avs)}.')
    if n == 'error': x['usage'] = f'Falló o hay un riesgo: dosis fuera de rango, pago rechazado. Siempre con icono y texto. Relleno, con blanco encima ({con(x["value"], "#FFFFFF")}), es la franja de alergias y nada más se ve así.'
FAM = '"IBM Plex Sans", system-ui, -apple-system, "Segoe UI", sans-serif'
T['type']['families'] = {'display': FAM, 'sans': FAM}
a, b = T['type']['groups']
a.update(name='Títulos y botones', note='IBM Plex Sans, la única letra del sistema: marca, saludos, títulos y botones. 300 grande solo en portada e inicio; 600 en títulos, nombres de app y botones.')
b.update(name='Interfaz y datos', note='IBM Plex Sans: párrafos, interfaz y todo dato clínico. La I, la l y el 1 no se confunden en dosis, folios y claves. Cifras del mismo ancho (font-variant-numeric: tabular-nums) en tablas y valores.')
for g in (a, b):
    for x in g['styles']:
        if x['name'] == 'button': x['usage'] = 'Botones y llamados a la acción.'
if not any(x['name'] == 'panel-width' for x in T['layout']['tokens']): T['layout']['tokens'].append({'name': 'panel-width', 'value': '416px', 'usage': 'Panel lateral: formularios de 7 a 12 campos, sin tapar la página.'})
json.dump(T, open(P + '/tokens.json', 'w'), indent=1, ensure_ascii=False)

# 2. Letra y ámbar en las muestras y guías que ya existían
GF = 'family=IBM+Plex+Sans:wght@300;400;500;600;700'
SUS = [('family=Outfit:wght@300..700&family=Lexend:wght@300..700', GF), ('"Outfit", "Segoe UI", system-ui, sans-serif', FAM), ('Outfit para la marca y los títulos; Lexend para cada dato.', 'IBM Plex Sans para todo.'),
       (',Outfit,', ',"IBM Plex Sans",'), (',Lexend,', ',"IBM Plex Sans",'), ('"Outfit"', '"IBM Plex Sans"'), ('"Lexend"', '"IBM Plex Sans"'), ('#A75F00', av), ('#F6EFE6', avs), ('#A05C03', on), ('#FBF1E3', avs)]
TXT = [('Outfit', 'IBM Plex Sans'), ('Lexend en todo el texto: su I con remates la distingue de l y 1.', 'IBM Plex Sans en todo el texto: su I con remates la distingue de l y 1.'), ('Lexend', 'IBM Plex Sans')]
for pat, ps in (('preview.html', SUS), ('README.md', TXT)):
    for f in glob.glob(f'{C}/*/{pat}'):
        s = o = lee(f)
        for x, y in ps: s = s.replace(x, y)
        if s != o: open(f, 'w').write(s)

# 3. Muestras nuevas
CSS0 = ''.join(lee(M + f'shell-r03/{c}.css') for c in ('base', 'shell', 'ajustes', '../overlays-r01/flotantes', 'marco'))
FIJO = '''
body{padding:20px;margin:0;background:#fff}.mz{display:grid;gap:20px;grid-template-columns:repeat(auto-fit,minmax(min(100%,17rem),1fr))}
.esc{border-radius:var(--radius-2xl);background:linear-gradient(90deg,#F0F3FB,#ECF6FA) #F5F7FB;border:1px solid var(--line);display:grid;place-items:center;grid-template-columns:minmax(0,1fr);padding:20px;overflow:hidden}.esc.vel{background:#A3ABBF}.esc.der{justify-items:end}
.ov.fijo{position:static;margin:0;width:100%;max-width:25rem;height:auto;max-height:none;animation:none;border-radius:24px}.ov.fijo .asa{display:none}.ov.fijo.lat{max-width:26rem}.ov.fijo.pal{max-width:35rem;border-radius:20px}.mn{position:static;animation:none}.fijo .tip .ibtn{background:#fff;border:1px solid var(--line-control)}
.hj{width:100%;background:#fff;border:1px solid var(--line);border-radius:18px;overflow:hidden}.hj-p{padding:20px}.nb{display:flex;align-items:center;gap:8px;padding:10px 14px;font:500 18px/24px var(--font-display)}.gd{display:grid;gap:18px;justify-items:start}.pie{font-size:14px;line-height:20px;color:var(--muted);margin-top:8px}.pie b{color:var(--ink);font-weight:600}.arr{display:flex;justify-content:flex-end;gap:8px;margin-bottom:12px}
.oc{display:grid;grid-template-columns:repeat(auto-fit,minmax(max(min(100%,9rem),22%),1fr));gap:12px}.oc>div{border:1px solid var(--line);border-radius:var(--radius-2xl);padding:22px 8px 20px;background:linear-gradient(90deg,#F0F3FB,#ECF6FA) #F5F7FB;display:grid}.oc .ape{gap:12px;grid-template-rows:auto 1fr auto}.oc .ape svg{width:64px;height:64px}.oc .ape b{font-size:17px;line-height:24px}
.quieto .aro,.quieto .lin::after,.quieto .esq::after{animation-play-state:paused}.des{font:600 15px/20px var(--font-display);text-decoration:underline;text-underline-offset:3px}
.pac{border:1px solid var(--line);border-radius:var(--radius-2xl);overflow:hidden;padding-bottom:18px;background:#fff}.pac h3{font:600 18px/26px var(--font-display);padding:14px 20px 0}.pac p{font-size:14px;line-height:20px;color:var(--muted);padding:0 20px}.pac .sig{padding:16px 20px 0}.id{font-weight:600;letter-spacing:.02em;color:var(--ink)}
'''
CSS1 = CSS0
for x, y in SUS: CSS1 = CSS1.replace(x, y)
def hoja(grupo, alto, cuerpo, css='', js='', ancho=''):
    return AJ.letra(f'<!-- @dsCard group="{grupo}" height={alto}{ancho} -->\n<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?{GF}&display=swap"><style>{AJ.css(CSS1 + css)}</style></head><body>{cuerpo}{f"<script>{js}</script>" if js else ""}</body></html>')
def comp(n, html, md=None):
    os.makedirs(f'{C}/{n}', exist_ok=True); open(f'{C}/{n}/preview.html', 'w').write(html); print(n, len(html.encode()) // 1024, 'KB')
    if md: open(f'{C}/{n}/README.md', 'w').write(f'# {n}\n\n{md.strip()}\n')
def esc(d, c='', pie=''): return f'<div><div class="esc {c}" inert>{d}</div>{f"<p class=pie>{pie}</p>" if pie else ""}</div>'

# 3a. El shell vivo: solo los datos de las apps que cada muestra necesita, para que pese poco
j = lambda x: json.dumps(x, ensure_ascii=False)
def shell(grupo, ks, extra='', despues=''):
    quien = {k: v for k, v in G['Q'].items() if k in {APPS[a]['quien'] for a in ks} | {'laura'}}; ver = sorted({x for q in quien.values() for x in q['apps']} | set(ks), key=list(APPS).index)
    A = {k: APPS[k] if k in ks else {'n': APPS[k]['n']} for k in ver}
    d = (f"const PC={j(G['PACIENTES'])},A={j(A)},Q={j(quien)},B={j({k: G['B'][k] for k in ks})},I={j(I)},SE={j({k: G['u'](k) for k in [*ver, 'medicalmanik']})},PAL={j(BA.PALABRA)},CU={j(BA.CUADRITOS)};"
         f"const FL={j({k: G['flota'](k, APPS[k]) for k in ks})}," + 'ESQ=' + G['datos'].rsplit(',ESQ=', 1)[1])
    s = cambia(lee(M + 'shell-r03/shell.js'), ("let app='expediente',quien='laura'", f"let app='{ks[0]}',quien='{APPS[ks[0]]['quien']}'"), (' else if(d.ir){cierra();abreApp(d.ir)}', ' else if(d.ir){cierra(true);FL[d.ir]?abreApp(d.ir):avisa(`${A[d.ir].n} no está en esta muestra`)}'))
    s = s.replace("elige($('[data-modo=normal]'))", "modo='normal';render()")
    cuerpo = '<div class="sh-marco" id="marco" data-ancho="esc"><div class="sh" id="sh"></div><div class="lin sh-lin" id="lin" hidden></div><div class="sh-cop" id="cop" role="status"></div></div><div class="oculto" id="dice" role="status"></div>'
    return hoja(grupo, 796, cuerpo, 'body{padding:16px;background:var(--canvas)}.sh-marco{width:100%!important;max-width:none!important;margin:0!important}', d + s + '\n' + extra + lee(M + 'shell-r03/flotar.js') + despues, ' width=1212')
md = lee(C + '/AppShell/README.md').split('\n\n', 1)[1]
md = cambia(md, ('Aprobado 2026-11-05 (`../../shell-r02/`).', 'Versión vigente: 2026-12-30 (`../../../../shell-r03/`). La muestra funciona: abre un paciente, el botón principal, los tres puntos de una fila, la búsqueda u otra app.'),
 ('- **Pie** (', '- **Búsqueda:** es un botón que abre BuscadorGeneral, también con Ctrl K. Las apps de dos o tres secciones no la llevan.\n- **Tablas:** la última columna es un botón de tres puntos que abre MenuAcciones. Una fila terminada no ofrece la acción irreversible.\n- **Mientras carga:** cambiar de sección muestra una línea bajo la barra sin borrar lo anterior; cambiar de app muestra AperturaApp. La barra y el menú no parpadean.\n- **Alergias:** en Expediente, Farmacia y Dental, la ficha del paciente empieza con su franja (CabeceraPaciente) y se queda fija al desplazarse.\n- **Fondo** [por confirmar]: un tinte de #F0F3FB a #ECF6FA que se apaga a los 260 px sobre «canvas», solo en la zona de contenido.\n- **Consultorio activo** [por confirmar]: arriba del menú, si la persona trabaja en más de uno.\n- **Celular con muesca:** barra, menú, pie y avisos dejan libre la orilla (`env(safe-area-inset-*)`). Letra en `rem`, para que crezca con la del teléfono.\n- **Pie** ('))
comp('AppShell', shell('Patrones', ['expediente', 'agenda', 'farmacia']), md)
FLY = "\nsetTimeout(()=>{const b=$('button[data-g]');if(b&&esRiel()){b.click();document.activeElement.blur()}},300);"
comp('BarraLateral', shell('Navegación', ['expediente'], 'riel=true;', FLY), lee(C + '/BarraLateral/README.md').split('\n\n', 1)[1].replace('Aprobada 2026-11-05.', 'Versión vigente: 2026-12-30.').replace('en filas de 40 px', 'en filas de 44 px') + '\n- **Menús:** aprobados los de Expediente, Agenda e Impulsa. Los de Suscripciones y facturación, Farmacia, Grupos, Dental y Administración están [por confirmar] (`../../../../shell-r03/`).')
comp('AppPequena', shell('Patrones', ['impulsa']), lee(C + '/AppPequena/README.md').split('\n\n', 1)[1].replace('Aprobada 2026-11-05.', 'Versión vigente: 2026-12-30.') + '\n- **Sin búsqueda:** con dos o tres secciones no hay buscador general.')

# 3b. Lo que aparece encima
E = CA.CASOS['expediente']; F = lambda *a, **k: PZ.formulario(*a, fijo=True, **k)
comp('Dialogo', hoja('Superposiciones', 500, '<div class="mz">' + esc(F('dl', ('Pedir estudio', 'Mariana Ruiz, expediente MR-0107', E['dlg'][2], ''), 'Pedir'), 'vel', '<b>Diálogo.</b> De 1 a 6 campos.') + esc(PZ.pregunta('cf', E['con'], fijo=True), 'vel', '<b>Confirmación.</b> Solo si no se puede deshacer.') + '</div>', FIJO),
 '''Diálogo: tarea corta que se termina sin salir de la vista. Versión vigente: 2026-12-30 (`../../../../overlays-r01/`). Se prueba en AppShell.

| Cuántos campos | Qué se usa | Ancho |
| --- | --- | --- |
| Ninguno | Confirmación | `dialog-sm`, 400 |
| De 1 a 6 | Diálogo | `dialog-md`, 560 |
| De 7 a 12, o hay que ver lo de atrás | PanelLateral | `panel-width`, 416 |
| Más de 12, varios grupos o pasos | Página | `form-max`, 640 |

- **Anatomía:** título con verbo y objeto, una línea de contexto, cerrar de 44 px; cuerpo, que es lo único que se desplaza; pie con «Cancelar» y el principal. Radio `radius-2xl`.
- **Detrás:** la página se oscurece y se desenfoca. Con «reducir transparencia», solo se oscurece.
- **Movimiento:** entra en 240 ms y sale en 150. Con «reducir movimiento», aparece sin deslizarse.
- **Celular (< 640 px):** hoja que sube desde abajo, con el principal arriba. Se cierra con la X, «Cancelar» o arrastrándola.
- **Foco:** al abrir va al primer campo; en una confirmación, al botón seguro. No sale del diálogo y al cerrar vuelve al botón que lo abrió. Usar `<dialog>` con `showModal()`.
- **Cerrar:** X, «Cancelar» o Esc. Con cambios sin guardar pregunta «¿Descartar los cambios?». Tocar fuera no cierra un formulario; sí una confirmación.
- **Nunca un diálogo sobre otro,** salvo la pregunta de descartar.
- **Guardar:** el botón muestra el aro y «Guardando…»; al terminar se cierra y AvisoBreve confirma. Si falla, sigue abierto con el error y los datos intactos.
- **Confirmación:** el título es la pregunta y el texto dice la consecuencia. El botón repite el verbo: «Sí, anular». Si la acción es cancelar, el otro dice «No, conservar». Nunca «Aceptar».
- **Si se puede deshacer, no se confirma:** se hace, y AvisoBreve ofrece «Deshacer». Falta confirmar [por confirmar] qué acciones de cada app son de verdad irreversibles.''')
comp('PanelLateral', hoja('Superposiciones', 760, esc(F('pl', (*E['lat'][:2], E['lat'][2], ''), 'Guardar', 'lat'), 'der'), FIJO),
 '''Panel lateral: formularios de 7 a 12 campos, o tareas en las que hay que seguir viendo la página. Aprobado 2026-12-30.

- **No lleva velo:** la página de atrás se puede leer, desplazar y usar.
- **Medidas:** `panel-width` (416 px), a 12 px de las orillas, radio `radius-2xl`.
- **Celular (< 640 px):** no hay espacio al lado, así que se vuelve hoja inferior con velo, como Dialogo.
- **Foco:** al abrir va al primer campo; como no bloquea la página, el foco sí puede salir. Al cerrar vuelve al botón que lo abrió.
- **Cerrar** con cambios sin guardar pregunta antes, igual que Dialogo.
- El consumidor provee: título, contexto, campos y el verbo del botón principal.''')
pal = f'<div class="ov fijo pal"><div class="pal-c">{ico("search")}<input value="pe" aria-label="Ejemplo"></div><div class="pal-l">{PZ.lista([("Pacientes", "users", "Lucía Peña", "LP-0131"), ("Acciones", "plus", "Pedir estudio", ""), ("Secciones", "clock", "Lista de espera", "")], "bg")}</div>{PZ.TEC}</div>'
comp('BuscadorGeneral', hoja('Superposiciones', 430, esc(pal, 'vel'), FIJO),
 '''Buscador general: pacientes, acciones y secciones de la app en un solo lugar. Aprobado 2026-12-30. Se prueba en AppShell.

- **Se abre** desde la búsqueda de la barra o con Ctrl K (⌘ K en Mac).
- **Teclado:** flechas para moverse, Enter para abrir, Esc para cerrar. El primer resultado ya está elegido.
- **No distingue acentos ni mayúsculas:** «andres» encuentra a Andrés.
- **Resultados por grupo,** con icono y, a la derecha, el dato que evita confundir homónimos (el expediente).
- **Sin resultados:** dice qué se buscó y propone otra palabra.
- **Celular:** ocupa toda la pantalla y no muestra las teclas.
- **Impulsa no lo lleva:** con dos secciones no hace falta.
- **Accesibilidad:** `combobox` con `listbox`; el elegido se anuncia con `aria-activedescendant`.''')
men = '<div class="mn">' + ''.join(f'<button type="button">{ico(i)}{t}</button>' for i, t in [('edit', 'Editar datos'), ('download', 'Descargar')]) + f'<hr><button type="button" class="mal">{ico("ban")}Quitar resultado</button></div>'
eti = f'<div class="fijo" style="padding-top:40px"><span class="tip"><span class="ibtn">{ico("download")}</span><span role="tooltip">Descargar receta</span></span></div>'
comp('MenuAcciones', hoja('Superposiciones', 310, '<div class="mz">' + esc(men, '', '<b>Menú de acciones.</b> Lo que se puede hacer con una fila.') + esc(eti, '', '<b>Etiqueta.</b> El nombre de un botón de solo icono.') + '</div>', FIJO + '.mz .esc{min-height:14rem}'),
 '''Menú de acciones: lo que se puede hacer con una fila, detrás de un botón de tres puntos. Aprobado 2026-12-30.

- **Lo peligroso va al final,** separado por una línea y en «error». Abre su confirmación (Dialogo).
- **De 2 a 5 acciones,** con icono y verbo. La más frecuente, primero.
- **Se cierra** al elegir, con Esc, al tocar fuera o al desplazar la página más de 24 px. El foco vuelve a los tres puntos.
- **Teclado:** `role="menu"`; flechas, Inicio y Fin se mueven entre acciones.
- **El botón** se llama «Acciones de Mariana Ruiz», no «Más».

**Etiqueta:** nombra un botón que solo tiene icono, al pasar el cursor o enfocarlo. Nunca contiene información que haga falta: en una pantalla táctil no aparece.''')
av_ = lambda t, x='': f'<div class="avb">{ico("ok")}<span>{t}</span>{x}</div>'
comp('AvisoBreve', hoja('Retroalimentación', 110, '<div style="display:flex;flex-wrap:wrap;gap:16px" inert>' + av_('Cita guardada') + av_('Cita movida a las 11:00', '<span class="des">Deshacer</span>') + '</div>', FIJO),
 '''Aviso breve: confirma que algo se hizo, sin interrumpir.

- **Si se puede revertir, «Deshacer».** Si no se puede, se confirma antes con Dialogo. Nunca los dos.
- **Abajo al centro,** 6 segundos, o 10 si lleva «Deshacer». Espera mientras el cursor o el foco están encima.
- **Un error nunca va aquí,** porque desaparece antes de que alguien lo lea. Va junto a lo que falló.
- **Accesibilidad:** `role="status"`. La acción también se puede revertir desde el objeto, por si el aviso ya se fue.
- El consumidor provee: el texto en pasado («Cita guardada») y, si aplica, cómo deshacer.''')

# 3c. Esperas
comp('AperturaApp', hoja('Esperas', 496, f'<div class="arr">{btn("b2", "Repetir", "id=rep")}</div><div class="oc" id="oc">' + ''.join(f'<div>{PZ.ape(k, "z" + k)}</div>' for k in APPS) + '</div>', FIJO, "document.getElementById('rep').onclick=()=>document.querySelectorAll('#oc>div').forEach(n=>n.replaceWith(n.cloneNode(true)))"),
 '''Apertura: lo que se ve al entrar a una app mientras llegan sus datos. Aprobada 2026-12-30.

- **La M se revela igual en todas** y nunca se deforma, gira ni cambia de color.
- **El objeto cian llega con su propio movimiento,** una sola vez, según lo que hace la app.
- **Siempre con palabras:** el nombre de la app y qué está pasando («Buscando las citas de hoy»).
- **No retrasa a nadie:** se quita en cuanto la pantalla está lista. Si carga en menos de 0.3 s, no aparece.
- **Reducir movimiento:** el sello aparece completo y quieto.
- **Accesibilidad:** `role="status"`; al terminar, el foco pasa al contenido.''')
sello = f'<img src="{G["u"]("expediente")}" width="36" height="36" alt="">'
comp('Cargando', hoja('Esperas', 700, f'<div id="q"><div class="arr">{btn("b2", "Pausar movimiento", "id=pau aria-pressed=false")}</div><div class="mz">'
 + esc(f'<div class="hj"><div class="nb">{sello}Expediente</div><div class="lin"></div><p class="hj-p">Resultados</p></div>', '', '<b>Línea.</b> Cambiar de sección, de 0.3 a 1 s.')
 + esc(f'<div class="hj">{PZ.esq}</div>', '', '<b>Forma de la pantalla.</b> De 1 a 10 s.')
 + esc(f'<div class="hj hj-p">{PZ.avz(E["archivo"])}<div style="margin-top:12px">{btn("b2", "Cancelar")}</div></div>', '', '<b>Avance.</b> Más de 10 s, con «Cancelar».')
 + esc(f'<div class="hj hj-p gd"><button type="button" class="btn b1">{PZ.ARO}<span>Guardando…</span></button><span class="gua">{PZ.ARO}Actualizando</span><span class="gua">{ico("ok")}Guardado a las 10:42</span></div>', '', '<b>Aro.</b> En el botón que se tocó, o junto al título.')
 + '</div></div>', FIJO + '.mz{grid-template-columns:repeat(auto-fit,minmax(min(100%,20rem),1fr))}.mz .esc{min-height:12rem}', "document.getElementById('pau').onclick=e=>{const b=e.currentTarget,p=b.getAttribute('aria-pressed')!=='true';b.setAttribute('aria-pressed',p);b.querySelector('span').textContent=p?'Reanudar movimiento':'Pausar movimiento';document.getElementById('q').classList.toggle('quieto',p)}"),
 '''Cargando: qué se muestra mientras se espera. Se elige por cuánto dura. Aprobado 2026-12-30.

| Espera | Qué se muestra | Por qué |
| --- | --- | --- |
| Menos de 0.3 s | Nada | Un parpadeo se siente más lento que no ver nada |
| De 0.3 a 1 s | Línea bajo la barra, o el aro dentro del botón | Confirma que se recibió el toque |
| De 1 a 10 s | La forma de la pantalla | Se sabe qué viene y dónde |
| Más de 10 s | Avance con porcentaje y «Cancelar» | La persona decide si espera |

- **Un solo loader a la vez.** Varios girando parecen varios problemas.
- **Nunca se tapa toda la pantalla por una parte.** Si carga la tabla, el menú se sigue usando.
- **Siempre hay palabras:** «Guardando…», «Actualizando», «68 %, faltan unos 12 segundos».
- **Reducir movimiento:** el aro gira tres veces más lento; la línea y la forma se quedan quietas.
- **Accesibilidad:** `role="status"` con texto; `aria-busy` en el botón, que no se puede tocar dos veces.''')

# 3d. Alergias
sig = lambda s: '<dl class="sig">' + ''.join(f'<div><dt>{t}</dt><dd>{v} <small>{m}</small></dd></div>' for t, v, m in s) + '</dl>'
def pac(c, i, t, n, s=''): p = G['PACIENTES'][n]; ed, ex = p['d'].split(', expediente '); return f'<div class="pac"><div class="al {c}">{ico(i)}<span>{t}</span></div><h3>{n}</h3><p>{ed}, expediente <span class="id">{ex}</span></p>{s}</div>'
comp('CabeceraPaciente', hoja('Datos', 390, pac('si', 'stop', 'Alergia: penicilina', 'Mariana Ruiz', sig(G['PACIENTES']['Mariana Ruiz']['s'])) + '<div class="mz" style="margin-top:20px">' + pac('no', 'ok', 'Sin alergias conocidas', 'Jorge Salas') + pac('fal', 'warn', 'Alergias sin registrar', 'Lucía Peña') + '</div>', FIJO),
 '''Cabecera del paciente: sus alergias, quién es y sus signos. En Expediente, Farmacia y Dental. Alergias rediseñadas el 2026-12-30.

- **Alergias en una franja** a todo lo ancho, arriba del nombre. No es una píldora: así no se confunde con un estado ni con un botón, y nada más en la pantalla se ve igual.
- **Con alergias:** «error» relleno, texto blanco de 16 px y octágono, que se usa solo para esto. Con varias, se escriben todas, aunque ocupe dos renglones.
- **Sin alergias conocidas:** «surface-soft» con palomita.
- **Alergias sin registrar:** «aviso-soft» con triángulo y el botón «Registrar alergias». No es lo mismo que no tener: nadie ha preguntado.
- **Se queda fija al desplazarse,** para que siga a la vista al escribir la receta.
- **Nombre** en 600; edad y expediente en `body-sm`. La clave en 600: la I, la l y el 1 no se confunden.
- **Signos** con cifras del mismo ancho y la unidad aparte en «muted».
- El consumidor provee: datos del paciente, alergias (lista, ninguna o sin registrar) y últimos signos con fecha.
- **Falta definir** qué ve la asistente en Agenda. Propuesta: solo «Tiene alergias», sin decir cuáles.''')
f = C + '/Estado/preview.html'; s = cambia(lee(f), ('Alergia: penicilina', 'No se envió')); open(f, 'w').write(s)
f = C + '/Estado/README.md'; s = cambia(lee(f), ('- Las alergias van siempre como error, en la cabecera del paciente.', '- **Las alergias no son un estado:** van en su propia franja, en CabeceraPaciente.')); open(f, 'w').write(s)
f = C + '/EncabezadoApp/README.md'; s = cambia(lee(f), ('- **Búsqueda y avisos** son opcionales de cada app, entre el nombre y las aplicaciones.', '- **Búsqueda y avisos** son opcionales de cada app, entre el nombre y las aplicaciones. La búsqueda es un botón que abre BuscadorGeneral.')); open(f, 'w').write(s)
f = C + '/Boton/preview.html'; s = lee(f); s, n = re.subn(r'(aria-busy="true"[^>]*>)<svg.*?</svg><span>[^<]*</span>', lambda m: m[1] + '<svg class="ico gira" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M21 12a9 9 0 1 1-6.219-8.56"/></svg><span>Guardando…</span>', s, count=1); assert n == 1; open(f, 'w').write(s)
f = C + '/Boton/README.md'; open(f, 'a').write('- **Mientras guarda:** el aro sustituye al icono, el texto dice «Guardando…» y no se puede tocar dos veces (`aria-busy`). Ver Cargando.\n')

# 4. Manual
R = lee(P + '/README.md')
R = cambia(R, ('La letra es Outfit en marca, títulos y botones, y Lexend en interfaz y datos: sustitutos libres de Filson Pro y Scandia.', 'La letra es IBM Plex Sans en todo.'),
 ('- Tema claro únicamente, como Manik Impulsa en producción.', f'- **Aviso en ámbar** (2026-12-30): `aviso` {av} ({con(av, "#FFFFFF")} con blanco), `aviso-soft` {avs} y `on-aviso-soft` {on} ({con(on, avs)}). El ocre anterior (#A75F00) se veía apagado y no se distinguía como aviso.\n- **Rojo relleno solo en la franja de alergias** y en el botón que confirma algo irreversible.\n- Tema claro únicamente, como Manik Impulsa en producción.'),
 ('- **Contenedor por tamaño:** confirmación · diálogo hasta 6 campos · panel lateral 7 a 12 (pendiente) · página.', '- **Contenedor por tamaño:** confirmación · diálogo hasta 6 campos · panel lateral de 7 a 12 · página.'),
 ('- **Diálogos:** `dialog-sm/md/lg` 400/560/720, `scrim` detrás, hoja inferior en celular, foco atrapado y de regreso, Esc con cambios pide descartar, clic fuera no cierra formularios.', '- **Diálogos:** ver «Lo que aparece encima».'),
 ('   **Tipografía (2026-11-09):** Outfit (títulos y botones) + Lexend (interfaz y datos), sustitutos de Filson Pro y Scandia.', '   **Vigente (2026-12-30):** IBM Plex Sans en todo.'),
 ('Medido: el texto corrido no cambia de ancho; botones +12–18 % y títulos +5–16 %.', 'Los anchos que da esa guía se midieron con la letra anterior.'),
 ('- Panel lateral (formularios de 7 a 12 campos con contexto visible).', '- Confirmar qué acciones de cada app son irreversibles; las demás usan «Deshacer».\n- Confirmar el fondo de las apps, el consultorio activo y los menús de Suscripciones y facturación, Farmacia, Grupos, Dental y Administración.\n- Definir qué ve la asistente en Agenda sobre las alergias.\n- En celular, «atrás» debe cerrar lo que esté abierto encima; todavía no lo hace.\n- El shell, los overlays y los loaders no se han probado en iPhone, Safari ni con lector de pantalla.'))
R = seccion(R, 'Tipografía', '''## Tipografía

Vigente desde el 2026-12-30: **IBM Plex Sans** (Google Fonts, licencia abierta) en todo. La jerarquía sale del tamaño y del peso. Sustituye a Outfit y Lexend.

- **Pesos:** 300 grande solo en portada e inicio; 400 en texto; 500 en datos; 600 en títulos, etiquetas y botones.
- **La I, la l y el 1 no se confunden:** en un expediente eso evita leer mal una dosis o una clave.
- Cifras del mismo ancho (`font-variant-numeric: tabular-nums`) en tablas, dosis y signos.
- Piso de 13 px: nada clínico por debajo. En código, `rem`, para que crezca con la letra del teléfono.
- Carga: `''' + GF + '''`.
- El logotipo es siempre el vector original; no se escribe «MedicalManik» con esta letra.
''')
R = seccion(R, 'App shell', '''## App shell (vigente desde el 2026-12-30)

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
''')
open(P + '/README.md', 'w').write(R)
J = json.load(open(P + '/design-system.json')); J['lastChange']['note'] = 'IBM Plex Sans en todo, aviso ámbar, franja de alergias, app shell nuevo con muestras que funcionan, y componentes nuevos: PanelLateral, BuscadorGeneral, MenuAcciones, AvisoBreve, AperturaApp y Cargando.'
json.dump(J, open(P + '/design-system.json', 'w'), indent=2, ensure_ascii=False)
for f in glob.glob(P + '/components/*/*') + [P + '/README.md', P + '/tokens.json']:
    m = re.findall(r'.{0,40}(?:Outfit|Lexend|A75F00|F6EFE6|A05C03).{0,30}', lee(f))
    if m: print('resto en', f[len(P):], m[:3])
