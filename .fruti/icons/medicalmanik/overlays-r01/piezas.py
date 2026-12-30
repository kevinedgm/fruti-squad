# Overlays y loaders: el HTML que comparten overlays.html, el app shell y la guía. Antes de usarlo: piezas.I.update(iconos)
import os, re, base64
D = os.path.dirname(os.path.abspath(__file__)); M = D + '/../'
from casos import CASOS
I = dict(edit='<path d="M12 20h9M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4Z"/>', basura='<path d="M3 6h18M19 6l-1 14a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2L5 6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/>', mas='<circle cx="5" cy="12" r="1"/><circle cx="12" cy="12" r="1"/><circle cx="19" cy="12" r="1"/>')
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

def avz(archivo): return f'<div class="avz"><div class="avz-t"><span class="avz-i">{ico("file")}</span><div><b>{archivo}</b><small>68 %, faltan unos 12 segundos</small></div></div><div class="avz-p" role="progressbar" aria-label="Subiendo archivo" aria-valuemin="0" aria-valuemax="100" aria-valuenow="68"><i style="--p:68%"></i></div></div>'
def formulario(i, d, boton, cls='', **k): return marco(i, d[0], d[1], campos(d[2]), btn('b3', 'Cancelar', 'data-cierra') + btn('b1', boton, f'data-guarda="{d[3]}"'), cls, **k)
def pregunta(i, q, **k): return marco(i, q[0], '', f'<p>{q[1]}</p>', btn('b3', 'No, conservar' if 'Cancelar' in q[4] else 'Cancelar', 'data-cierra autofocus') + btn('b5', q[2], f'data-guarda="{q[3]}"'), 'chico', **k)
verbo = lambda t: 'Guardar' if t.startswith('Nuev') else t.split()[0]
