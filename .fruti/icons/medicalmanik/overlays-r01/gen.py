# Overlays y loaders de las apps · r01. python3 gen.py → overlays.html
import os, re, json, sys
D = os.path.dirname(os.path.abspath(__file__)); M = D + '/../'; sys.path[:0] = [M + 'shell-r03']; sys.dont_write_bytecode = True
import ajustes as AJ, base64
from apps import APPS, PACIENTES
sys.path.insert(0, D); from casos import CASOS
I = json.loads(re.search(r',I=(\{.*?\}),SE=', open(M + 'shell-r03/shell.html').read(), re.S)[1])
I.update(edit='<path d="M12 20h9M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4Z"/>', basura='<path d="M3 6h18M19 6l-1 14a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2L5 6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/>', mas='<circle cx="5" cy="12" r="1"/><circle cx="12" cy="12" r="1"/><circle cx="19" cy="12" r="1"/>')
ico = lambda n, c='ico': f'<svg class="{c}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[n]}</svg>'
btn = lambda c, t, x='', i='': f'<button type="button" class="btn {c}" {x}>{ico(i) if i else ""}<span>{t}</span></button>'
ARO = '<span class="aro" aria-hidden="true"></span>'
def marco(i, tit, sub, cuerpo, pie, cls='', rol='', fijo=False):
    x = 'div' if fijo else 'dialog'; k = i + ('f' if fijo else '')
    cab = f'<div class="ov-h"><div><h2 id="{k}t">{tit}</h2>{f"<p>{sub}</p>" if sub else ""}</div><button type="button" class="ibtn" data-cierra aria-label="Cerrar">{ico("x")}</button></div>'
    a = 'class="ov fijo ' + cls + '"' if fijo else f'class="ov {cls}" id="{i}" aria-labelledby="{k}t" {rol}'
    return f'<{x} {a}><div class="asa" aria-hidden="true"></div>{cab}<div class="ov-b">{cuerpo.replace("ID", k)}</div><div class="ov-f">{pie}</div></{x}>'
def lista(o, k, sel=0):
    r, g = '', ''
    for n, (s, i, t, x) in enumerate(o):
        if s != g: r += ('</div>' if g else '') + f'<div role="group" aria-label="{s}"><h3 aria-hidden="true">{s}</h3>'; g = s
        r += f'<div class="pal-o" role="option" id="{k}{n}" aria-selected="{str(n == sel).lower()}">{ico(i)}<span>{t}</span>{f"<small>{x}</small>" if x else ""}</div>'
    return r + '</div>'
TEC = '<div class="pal-t"><span><kbd>↑</kbd> <kbd>↓</kbd> moverse</span><span><kbd>Enter</kbd> abrir</span><span><kbd>Esc</kbd> cerrar</span></div>'
def M_(k, uid):
    s = open(M + f'final/svg/{k}.svg').read(); s = re.sub(r'<title>.*?</title>| role="img"| aria-label="[^"]*"', '', s); s = re.sub(r'(id="|url\(#)([cr]-)', rf'\1{uid}\2', s).replace('<svg ', '<svg aria-hidden="true" ')
    a = s.index('</defs>') + 7; z = s.rindex('<g transform="translate'); s = s[:a] + '<g class="obj">' + s[a:z].replace('<path ', '<path pathLength="1" ') + '</g>' + s[z:]; p = s.rindex('<path clip-path')
    return s[:p] + f'<clipPath id="{uid}v"><rect class="rev" width="100" height="100"/></clipPath><g clip-path="url(#{uid}v)">' + s[p:].replace('/></g></svg>', '/></g></g></svg>')

def campos(filas):
    n, h = 0, ''
    for f in filas:
        r = ''
        for e, v, *o in f:
            n += 1; t = {'Teléfono': 'tel', 'Correo': 'email'}.get(e, 'text')
            r += f'<div class="campo"><label for="ID{n}">{e}{" <span class=opc>(opcional)</span>" if o else ""}</label><input class="in" id="ID{n}" type="{t}" value="{v}" autocomplete="off"></div>'
        h += f'<div class="dos">{r}</div>' if len(f) > 1 else r
    return h
esq = '<div class="esq" aria-hidden="true">' + ''.join(f'<div style="--l:{l}%"><i></i><i></i><i></i><i></i></div>' for l in (86, 62, 74, 55)) + '</div>'
uri = lambda k: 'data:image/svg+xml;base64,' + base64.b64encode(open(M + f'final/svg/{k}.svg', 'rb').read()).decode()
def ape(k, u): c = CASOS[k]; return f'<div class="ape m-{c["mueve"]}">{M_(k, u)}<div><b>{c["n"]}</b><p>{c["frase"]}</p></div><div class="lin"></div></div>'
def esc(t, uso, fondo, dentro, abre, velo=True, cls=''):
    return f'<article class="es"><div class="esc {cls}" inert>{fondo}{"<div class=velo></div>" if velo else ""}<div class="enc">{dentro}</div></div><h3>{t}</h3><p>{uso}</p>{abre}</article>'
def lo(t, uso, cuerpo, pie=''): return f'<article class="es"><div class="car">{cuerpo}</div><h3>{t}</h3><p>{uso}</p>{pie}</article>'
def opciones(k):
    a, c = APPS[k], CASOS[k]; ic = next(x[0] for x in a['nav'] if x[1] in (a['activo'][0], c['grupo'])) if c['grupo'] != 'Pacientes' else 'users'
    r = [(c['grupo'], ic, f[0], PACIENTES[f[0]]['d'].split('expediente ')[-1] if f[0] in PACIENTES else f[1]) for f in a['filas'][:3]]
    return r + [('Acciones', 'plus', x, '') for x in dict.fromkeys((c['dlg'][0], a['cta']))] + [('Secciones', x[0], x[1], '') for x in a['nav'][1:4]]
def app(k):
    a, c = APPS[k], CASOS[k]; tit = a['activo'][-1]; gente = c['grupo'] not in ('Facturas', 'Campañas'); icn = next(x[0] for x in a['nav'] if x[1] == a['activo'][0])
    ini = lambda n: ''.join(p[0] for p in n.split() if p not in ('Dra.', 'Dr.'))
    fila = lambda f: f'<div class="fi"><span class="av">{ini(f[0]) if gente else ico(icn)}</span><span><b>{f[0]}</b><small>{f[1]}</small></span></div>'
    tab = lambda n: ''.join(map(fila, a['filas'][:n])); fondo = f'<div class="tras"><b>{tit}</b><div class="lista">{tab(4)}</div></div>'
    d, q, l = c['dlg'], c['con'], c['lat']; no = 'No, conservar' if 'Cancelar' in q[4] else 'Cancelar'
    DLG = dict(i='cita', tit=d[0], sub=d[1], cuerpo=campos(d[2]), pie=btn('b3', 'Cancelar', 'data-cierra') + btn('b1', 'Guardar' if d[0].startswith('Nuev') else d[0].split()[0], f'data-guarda="{d[3]}"'))
    CON = dict(i='borra', tit=q[0], sub='', cuerpo=f'<p>{q[1]}</p>', pie=btn('b3', no, 'data-cierra autofocus') + btn('b5', q[2], f'data-guarda="{q[3]}"'), cls='chico')
    LAT = dict(i='datos', tit=l[0], sub=l[1], cuerpo=campos(l[2]), pie=btn('b3', 'Cancelar', 'data-cierra') + btn('b1', 'Guardar', f'data-guarda="{l[3]}"'), cls='lat')
    M1 = [('edit', 'Editar', f'Abriría «{c["cosa"]}» para editar'), ('download', 'Descargar', 'Descarga lista')]
    MEN = ''.join(f'<button type="button" role="menuitem" tabindex="-1" data-hecho="{h}">{ico(i)}{t}</button>' for i, t, h in M1) + f'<hr><button type="button" role="menuitem" tabindex="-1" class="mal" data-abre="borra">{ico("ban")}{q[4]}</button>'
    O = opciones(k); acc = [x for x in O if x[0] == 'Acciones'] + O[-3:-1]
    BUS = esc('Buscador general', 'Para ir a cualquier parte sin recorrer el menú. Se abre con Ctrl K.', fondo, f'<div class="ov fijo pal"><div class="pal-c">{ico("search")}<input value="" placeholder="{a["busca"]}" aria-label="Ejemplo"></div><div class="pal-l">{lista(acc, "pf")}</div>{TEC}</div>', btn('b2', 'Abrir buscador', 'data-abre="pal"')) if a['busca'] else \
      f'<article class="es"><div class="esc" inert>{fondo}</div><h3>Buscador general</h3><p>{c["n"]} no lo lleva. Tiene {len(a["nav"])} secciones y todo está a la vista.</p></article>'
    PAL = f'<dialog class="ov pal" id="pal" aria-label="Buscar en {c["n"]}"><div class="pal-c">{ico("search")}<input id="palq" role="combobox" aria-expanded="true" aria-controls="pall" aria-autocomplete="list" aria-label="{a["busca"]}" placeholder="{a["busca"]}" autocomplete="off"><button type="button" class="ibtn" data-cierra aria-label="Cerrar">{ico("x")}</button></div><div class="pal-l" id="pall" role="listbox" aria-label="Resultados"></div><div class="pal-v" id="palv" role="status" hidden></div>{TEC}</dialog>' if a['busca'] else ''
    desc = f'Descargar {c["cosa"].lower()}'
    OV = esc('Diálogo', 'Tarea corta, hasta 6 campos. Lo de atrás se desenfoca porque no hace falta verlo.', fondo, marco(**DLG, fijo=True), btn('b2', 'Abrir diálogo', 'data-abre="cita"')) \
      + esc('Confirmación', 'Solo para lo que no se puede deshacer. Dice qué pasa, y el foco empieza en la salida segura.', fondo, marco(**CON, fijo=True), btn('b2', 'Abrir confirmación', 'data-abre="borra"')) \
      + esc('Panel lateral', 'De 7 a 12 campos, o cuando hay que consultar lo de atrás. No lleva velo y la página se sigue usando.', fondo, marco(**LAT, fijo=True), btn('b2', 'Abrir panel', 'data-abre="datos"'), False, 'der') + BUS \
      + esc('Menú de acciones', 'Lo que se puede hacer con una fila. Lo peligroso va al final, separado.', fondo, f'<div class="mn fijo">{MEN}</div>', btn('b2', 'Abrir menú', 'id="bmn" aria-haspopup="menu" aria-expanded="false"', 'mas'), False, 'men') \
      + esc('Etiqueta', 'Dice el nombre de un botón que solo tiene icono. Nunca lleva información que haga falta.', fondo, f'<div class="fijo"><span class="tip"><span class="ibtn">{ico("download")}</span><span role="tooltip">{desc}</span></span></div>', f'<span class="tip"><button type="button" class="ibtn" aria-label="{desc}" style="border-color:var(--line-control);background:#fff">{ico("download")}</button><span role="tooltip" aria-hidden="true">{desc}</span></span>', False, 'etq')
    LO = lo('Abrir la app', 'La M se revela como un pulso y llega su objeto. Ocurre una vez; si tarda más, solo sigue la línea.', f'<div id="apc">{ape(k, "a")}</div>', btn('b2', 'Repetir', 'id="rep"')) \
      + lo('Cargar una pantalla', 'La forma de lo que viene, con una sola luz que la cruza. Nada brinca al llegar.', f'<div class="hj">{esq}</div>') \
      + lo('Cambiar de sección', 'Una línea bajo la barra. Lo anterior sigue visible hasta que llega lo nuevo.', f'<div class="hj"><div class="nb"><img src="{uri(k)}" width="36" height="36" alt="">{c["n"]}</div><div class="lin"></div><div class="lista">{tab(2)}</div></div>') \
      + lo('Actualizar datos', 'Los datos se quedan a la vista y se pueden seguir leyendo. Solo se avisa junto al título.', f'<div class="hj" id="act"><div class="ac-t"><b>{tit}</b><span class="gua">{ARO}Actualizando</span></div><div class="dat lista">{tab(3)}</div></div>') \
      + lo('Subir un archivo', 'Si se sabe cuánto falta, se dice. Siempre se puede cancelar.', f'<div class="hj pad" id="sub"><div class="avz"><div class="avz-t"><span class="avz-i">{ico("file")}</span><div><b>{c["archivo"]}</b><small>68 %, faltan unos 12 segundos</small></div></div><div class="avz-p" role="progressbar" aria-label="Subiendo archivo" aria-valuemin="0" aria-valuemax="100" aria-valuenow="68"><i style="--p:68%"></i></div></div></div>', btn('b2', 'Subir de nuevo', 'id="bsub"') + btn('b3', 'Cancelar', 'id="bcan" hidden')) \
      + lo('Guardar', 'En el botón, si la persona lo tocó. Junto al título, si se guarda solo.', f'<div class="hj pad gd">{btn("b1", "Guardando…", "aria-busy=true tabindex=-1").replace("<span>", ARO + "<span>", 1)}<span class="gua">{ARO}Guardando cambios</span><span class="gua">{ico("ok")}Guardado a las 10:42</span></div>')
    return f"""<section><h2>Overlays en {c["n"]}</h2><p>Se elige por cuánto interrumpe. Mientras menos tape, mejor.</p><div class="gr">{OV}</div>
<ul class="rg"><li><b>Entra en 240 ms y sale en 150.</b> Al abrir hay que entender de dónde vino. Al cerrar solo estorba.</li><li><b>Con cambios sin guardar, cerrar pregunta antes.</b> Pruébalo: abre el diálogo, cambia un campo y pulsa Esc.</li><li><b>En celular, los diálogos suben desde abajo.</b> También se cierran arrastrándolos.</li><li><b>Al cerrar, el foco vuelve al botón que lo abrió.</b></li></ul></section>
<section><h2>Loaders en {c["n"]}</h2><p>Se elige por cuánto dura la espera y por qué tanto se sabe de ella.</p><div class="btns">{btn("b2", "Pausar movimiento", 'id="pau" aria-pressed="false"')}{btn("b2", "Ver una carga completa", 'id="todo"')}</div><div class="gr t" id="lo">{LO}</div></section>
{marco(**DLG)}{marco(**CON, rol='role="alertdialog"')}{marco(**LAT)}{PAL}<div class="mn" id="mn" popover role="menu" aria-label="Acciones">{MEN}</div><template id="tape">{ape(k, "b")}</template>"""
def tabla(c, f): return '<div class="tw" tabindex="0" role="region" aria-label="Tabla"><table><thead><tr>' + ''.join(f'<th scope="col">{x}</th>' for x in c) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<{"th scope=row" if i == 0 else "td"}>{x}</{"th" if i == 0 else "td"}>' for i, x in enumerate(r)) + '</tr>' for r in f) + '</tbody></table></div>'
CSS = '''
body{background:#fff;padding:0}.pg{max-width:1240px;margin:auto;padding:48px max(24px,var(--sar)) 96px max(24px,var(--sal));display:grid;gap:72px;grid-template-columns:minmax(0,1fr)}.pg section{display:grid;gap:24px;grid-template-columns:minmax(0,1fr)}.pg h1{font-size:40px;line-height:48px}.pg header p,.pg section>p{color:var(--muted);max-width:66ch;margin-top:10px}.pg section>p{margin-top:-14px}.pg section>h2{font-size:28px;line-height:36px}
.gr{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:40px 24px}.gr.t{grid-template-columns:repeat(3,minmax(0,1fr))}.es{display:grid;gap:6px;align-content:start;justify-items:start;min-width:0}.es>h3{margin-top:10px}.es>p{color:var(--muted);font-size:15px;line-height:22px;max-width:56ch}.es>.btn,.es>.tip,.es>.btns{margin-top:8px}
.esc,.car{isolation:isolate;width:100%;height:484px;border-radius:24px;border:1px solid var(--line);position:relative;overflow:hidden;background:linear-gradient(180deg,rgba(245,247,251,0) 0,#F5F7FB 260px),linear-gradient(90deg,#F0F3FB,#ECF6FA) #F5F7FB}.car{height:300px;display:grid;place-items:center;padding:20px}.tras{padding:24px}.tras>b{font:600 22px/30px var(--font-display);display:block;margin-bottom:14px}
.lista{background:#fff;border:1px solid var(--line);border-radius:18px;overflow:hidden}.hj .lista,.hj>.lista{border:0;border-radius:0}.fi{display:flex;gap:12px;align-items:center;padding:12px 16px;border-bottom:1px solid var(--line)}.fi:last-child{border:0}.fi span:nth-child(2){flex:1;min-width:0}.fi b{display:block;font-weight:600;font-size:15px;line-height:20px}.fi small{font-size:14px;line-height:20px;color:var(--muted)}.av{width:36px;height:36px;border-radius:50%;background:var(--manik-soft);color:var(--manik);display:grid;place-items:center;font-weight:600;font-size:13px;flex:none}
.velo{position:absolute;inset:0;background:rgba(15,28,63,.38);backdrop-filter:blur(5px)}.enc{position:absolute;inset:0;display:grid;place-items:center;padding:20px}.ov.fijo{position:static;margin:0;width:100%;max-width:var(--w,25rem);max-height:100%}.ov.fijo.pal{--w:27rem;align-self:start;margin-top:32px}.ov.fijo .asa{display:none}.der .enc{place-items:stretch end;padding:12px}.ov.fijo.lat{width:min(100%,20rem);max-height:none;height:100%;animation:none}.mn.fijo{position:static}.men .enc{place-items:start end;padding:96px 28px}.etq .enc>.fijo .ibtn{background:#fff;border:1px solid var(--line-control)}
.hj{width:100%;background:#fff;border:1px solid var(--line);border-radius:18px;overflow:hidden}.ac-t{display:flex;justify-content:space-between;align-items:center;padding:10px 16px;border-bottom:1px solid var(--line)}.ac-t b{font:600 16px/24px var(--font-display)}.pad{padding:22px}.gd{display:grid;gap:18px;justify-items:start}.nb{display:flex;align-items:center;gap:8px;padding:10px 14px;font:500 18px/24px var(--font-display)}.btns{display:flex;gap:8px;flex-wrap:wrap}.quieto .aro,.quieto .lin::after,.quieto .esq::after{animation-play-state:paused}
.btn .aro{width:18px;height:18px}.rg{margin:0;padding-left:20px;display:grid;gap:8px;max-width:70ch}.rg li::marker{color:var(--cian)}.rg b{font-weight:600}.tw table{width:100%;border-collapse:collapse}.tw th,.tw td{text-align:left;padding:12px 16px;border-bottom:1px solid var(--line);font-size:15px;line-height:22px}.tw thead th{background:var(--surface-soft);color:var(--muted)}.tw tr:last-child :is(th,td){border-bottom:0}
.sel{position:sticky;top:0;z-index:10;background:rgba(255,255,255,.94);backdrop-filter:blur(10px);border-bottom:1px solid var(--line);margin:0 calc(50% - 50vw);padding:10px calc(50vw - 50%);display:flex;gap:16px;align-items:center;justify-content:space-between}.sel>p{font-size:15px;line-height:22px;color:var(--muted);margin:0}.sel>p b{color:var(--ink);font-weight:600}.sel div{display:flex;gap:4px;flex:none}.sel button{width:52px;height:52px;border:1px solid transparent;border-radius:16px;background:none;display:grid;place-items:center;cursor:pointer;padding:0}.sel button:hover{background:var(--canvas)}.sel button[aria-pressed=true]{background:var(--manik-soft);border-color:var(--manik)}.sel img{width:34px;height:34px;display:block}.sel label{display:none}html{scroll-padding-top:90px}
.oc{display:grid;grid-template-columns:repeat(auto-fit,minmax(max(min(100%,11rem),22%),1fr));gap:16px}.oc>div{border:1px solid var(--line);border-radius:24px;padding:28px 14px 24px;background:linear-gradient(90deg,#F0F3FB,#ECF6FA) #F5F7FB;display:grid;align-content:start;justify-items:center}.oc .ape svg{width:72px;height:72px}.oc .ape{gap:14px;grid-template-rows:auto 1fr auto;height:100%}#cont{display:contents}.av .ico{width:18px;height:18px}
#cop{position:fixed;inset:auto 16px calc(24px + var(--sab));display:flex;justify-content:center;pointer-events:none;z-index:40}.avb{display:flex;align-items:center;gap:10px;min-height:48px;background:var(--ink);color:#fff;border-radius:14px;padding:4px 18px;font-size:15px;line-height:22px;box-shadow:var(--shadow-pop);animation:ent var(--ent) var(--cur)}
#demo{position:fixed;inset:0;z-index:20;background:#F5F7FB}#demo .ape{height:100%}#demo[hidden]{display:none}
@media(max-width:1000px){.gr.t{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:760px){.oc{grid-template-columns:repeat(auto-fit,minmax(min(100%,8.5rem),1fr));gap:12px}.oc .ape b{font-size:17px;line-height:24px}.oc>div{padding:20px 10px}.sel{padding-inline:16px}.sel>p,.sel div{display:none}.sel label{display:flex;align-items:center;gap:12px;width:100%;font-weight:600;font-size:15px}.sel select{flex:1;min-width:0;min-height:44px;font:400 16px/22px var(--font-sans);color:var(--ink);background:#fff;border:1px solid var(--line-control);border-radius:12px;padding:6px 10px}.gr,.gr.t{grid-template-columns:minmax(0,1fr)}.pg{padding-inline:16px;padding-top:32px;gap:56px}.pg h1{font-size:32px;line-height:40px}.car{padding:16px}.tw th,.tw td{padding:10px}}
@media(max-width:639px){.enc{padding:0;place-items:end stretch}.der .enc{place-items:end stretch;padding:0}.men .enc{padding:90px 16px;place-items:start end}.etq .enc{place-items:center}.ov.fijo,.ov.fijo.lat{max-width:none;width:100%;height:auto;max-height:94%;border-radius:24px 24px 0 0}.ov.fijo .asa{display:block}.ov.fijo.pal{height:100%;max-height:none;margin:0;border-radius:0;align-self:stretch}.esc{height:500px}}
@media(prefers-reduced-motion:reduce){.avb{animation:none}}
@media(max-height:560px){.sel{position:static}}
'''
css = AJ.css(''.join(open(M + f'shell-r03/{c}.css').read() for c in ('base', 'shell', 'ajustes')) + open(D + '/flotantes.css').read() + CSS)
K = list(CASOS)
sel = '<div role="group" aria-label="Elegir app">' + ''.join(f'<button type="button" data-app="{k}" aria-pressed="{str(k == K[0]).lower()}" aria-label="{CASOS[k]["n"]}" title="{CASOS[k]["n"]}"><img src="{uri(k)}" alt=""></button>' for k in K) + '</div><label>Ver en<select id="sapp">' + ''.join(f'<option value="{k}">{CASOS[k]["n"]}</option>' for k in K) + '</select></label>'
html = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>Overlays y loaders · MedicalManik</title><link rel="stylesheet" href="https://fonts.googleapis.com/css2?{AJ.GF}&display=swap"><style>{css}</style></head><body><main class="pg">
<header><h1>Overlays y loaders</h1><p>Las piezas son las mismas en las ocho apps. Cambian el sello, los datos y lo que está en riesgo. Elige una app y pruébalas.</p></header>
<div class="sel"><p>Viendo <b id="nom">{CASOS[K[0]]["n"]}</b></p>{sel}</div>
<section><h2>Así abre cada app</h2><p>La M siempre se revela igual. El objeto cian llega con un movimiento que le corresponde: el carrito rueda, la tapa baja, el engrane gira.</p><div class="btns">{btn("b2", "Repetir las ocho", 'id="rep8"')}</div><div class="oc" id="oc">{"".join(f"<div>{ape(k, 'g' + k)}</div>" for k in K)}</div></section>
<div id="cont">{app(K[0])}</div>
<section><h2>Reglas de los loaders</h2>{tabla(["Espera", "Qué se muestra", "Por qué"], [["Menos de 0.3 s", "Nada", "Un parpadeo se siente más lento que no ver nada"], ["De 0.3 a 1 s", "Línea bajo la barra, o el aro dentro del botón", "Confirma que se recibió el toque"], ["De 1 a 10 s", "La forma de la pantalla", "Se sabe qué viene y dónde"], ["Más de 10 s", "Avance con porcentaje y «Cancelar»", "La persona decide si espera"]])}
<ul class="rg"><li><b>Un solo loader a la vez.</b> Varios girando parecen varios problemas.</li><li><b>Nunca se tapa toda la pantalla por una parte.</b> Si carga la tabla, el menú se sigue usando.</li><li><b>Siempre hay palabras.</b> El movimiento solo no dice qué pasa, y hay quien lo tiene apagado.</li></ul></section></main>
<dialog class="ov chico" id="desc" role="alertdialog" aria-labelledby="desct"><div class="asa" aria-hidden="true"></div><div class="ov-h"><h2 id="desct">¿Descartar los cambios?</h2></div><div class="ov-b"><p>Se perderá lo que escribiste.</p></div><div class="ov-f">{btn("b3", "Seguir editando", "data-cierra autofocus")}{btn("b5", "Sí, descartar", 'id="sides"')}</div></dialog>
<div id="demo" hidden role="status"></div><div id="cop" role="status"></div>
{"".join(f'<template id="t-{k}">{app(k)}</template>' for k in K)}<script>const OPS={json.dumps({k: opciones(k) for k in K}, ensure_ascii=False)},NOM={json.dumps({k: [CASOS[k]["n"], APPS[k]["activo"][-1]] for k in K}, ensure_ascii=False)},IC={json.dumps({k: ico(k) for k in {o[1] for k in K for o in opciones(k)} | {"ok", "file"}})},ESQ={json.dumps(esq)};let cual="{K[0]}",OPC=OPS[cual];
{open(D + "/flotantes.js").read()}</script></body></html>"""
open(D + '/overlays.html', 'w').write(AJ.letra(html)); print(len(html))
