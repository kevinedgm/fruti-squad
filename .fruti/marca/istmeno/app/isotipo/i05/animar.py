# Jícara animada. Círculo (r<=30) y cuenco (30<=r<=46) son concéntricos: girar cada pieza sobre ese centro nunca las encima.
# La holgura va en una capa aparte: Chromium ignora la propiedad «scale» animada junto a «transform» en SVG.
# «holgura» encoge el círculo mientras se mueve para que se siga viendo la separación.
import sys; sys.dont_write_bytecode=True; sys.path[:0]=['../i04','../i03','../i02']
from jicara import V
from shapely import affinity
g=V['jicara']; x0,y0,x1,y1=g.bounds; k=94/max(x1-x0,y1-y0); dx,dy=50-(x0+x1)/2*k,50-(y0+y1)/2*k
cx,cy=round(50*k+dx,2),round(50*k+dy,2)
def d(p):
    p=affinity.translate(affinity.scale(p,k,k,origin=(0,0)),dx,dy).simplify(.02)
    return 'M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in list(p.exterior.coords)[:-1])+'Z'
cir,cue=sorted(g.geoms,key=lambda p:p.centroid.y)
ANIM={
'entrada':'''.jic-entrada__cuenco{animation:jic-entrada-cuenco 2s ease-in-out both}
.jic-entrada__circulo{animation:jic-entrada-circulo 2s ease-in-out both}
.jic-entrada__holgura{animation:jic-entrada-holgura 2s ease-in-out both}
@keyframes jic-entrada-cuenco{0%{opacity:0;transform:rotate(10deg)}14%{opacity:1}30%{transform:rotate(0)}36%{transform:translateY(3px) rotate(-3deg)}50%{transform:rotate(-13deg)}66%{transform:rotate(8deg)}81%{transform:rotate(-4deg)}92%{transform:rotate(1.5deg)}100%{transform:none}}
@keyframes jic-entrada-circulo{0%{opacity:0;transform:translateY(-44px) rotate(-38deg);animation-timing-function:cubic-bezier(.55,0,.9,.5)}14%{opacity:1}34%{opacity:1;transform:translateY(0) rotate(0)}46%{transform:rotate(17deg)}62%{transform:rotate(-12deg)}77%{transform:rotate(7deg)}90%{transform:rotate(-2.5deg)}100%{transform:none}}
@keyframes jic-entrada-holgura{0%,82%{transform:scale(.91)}100%{transform:scale(1)}}''',
'cargando':'''.jic-cargando__cuenco{animation:jic-cargando-cuenco 2.4s ease-in-out infinite}
.jic-cargando__circulo{animation:jic-cargando-circulo 2.4s cubic-bezier(.6,.05,.3,1) infinite}
.jic-cargando__holgura{animation:jic-cargando-holgura 2.4s ease-in-out infinite}
@keyframes jic-cargando-cuenco{0%,100%{transform:rotate(0)}25%{transform:rotate(-11deg)}65%{transform:rotate(9deg)}85%{transform:rotate(-2deg)}}
@keyframes jic-cargando-holgura{0%,100%{transform:scale(1)}18%,80%{transform:scale(.89)}}
@keyframes jic-cargando-circulo{to{transform:rotate(360deg)}}'''}
def svg(n):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" class="jic-{n}" viewBox="0 0 100 100" fill="currentColor" aria-hidden="true"><style>.jic-{n}{{overflow:visible}}.jic-{n}__cuenco,.jic-{n}__circulo,.jic-{n}__holgura{{transform-box:view-box;transform-origin:{cx}px {cy}px}}
{ANIM[n]}
@media (prefers-reduced-motion:reduce){{.jic-{n}__cuenco,.jic-{n}__circulo,.jic-{n}__holgura{{animation:none}}}}</style><path class="jic-{n}__cuenco" d="{d(cue)}"/><g class="jic-{n}__holgura"><path class="jic-{n}__circulo" d="{d(cir)}"/></g></svg>'''
S={n:svg(n) for n in ANIM}
for n,s in S.items(): open(f'jicara-{n}.svg','w').write(s); print(n,len(s),'bytes; centro',cx,cy)
open('demo.html','w').write(f'''<!doctype html><html lang=es><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Jícara animada</title><style>
*{{box-sizing:border-box}}body{{margin:0;padding:20px;background:#FAF6F3;color:#29211D;font:16px/1.45 Archivo,system-ui,sans-serif}}h1{{font-size:22px;margin:0 0 16px}}h2{{font-size:17px;margin:14px 0 2px}}p{{margin:0;color:#695E58}}main{{display:grid;grid-template-columns:repeat(auto-fit,minmax(270px,1fr));gap:24px;max-width:900px}}svg{{display:block;width:100%}}
.e{{height:360px;border-radius:20px;background:#67041F;color:#DFA015;display:grid;place-items:center;overflow:hidden}}.e>div{{width:170px}}.c{{background:#fff;color:#67041F;border:1px solid #DBD2CE;align-content:center;gap:16px}}.c>div{{width:84px}}.c span{{color:#29211D;font-weight:600}}
button{{font:inherit;font-weight:700;margin-top:12px;min-height:44px;padding:10px 18px;border:0;border-radius:8px;background:#29211D;color:#fff;cursor:pointer}}button:focus-visible{{outline:3px solid #861A2F;outline-offset:3px}}</style>
<h1>Jícara animada</h1><main><section><div class=e><div id=ent>{S['entrada']}</div></div><h2>Entrada</h2><p>Al abrir la app. Se reproduce una vez, 2 segundos.</p><button id=otra>Repetir entrada</button></section>
<section><div class="e c" role=status><div>{S['cargando']}</div><span>Guardando lote…</span></div><h2>Cargando</h2><p>Mientras la app trabaja. Se repite hasta terminar.</p><button id=pausa aria-pressed=false>Pausar</button></section></main>
<script>const e=document.getElementById('ent'),h=e.innerHTML;otra.onclick=()=>{{e.innerHTML=h}};pausa.onclick=()=>{{const p=pausa.getAttribute('aria-pressed')!=='true';pausa.setAttribute('aria-pressed',p);pausa.textContent=p?'Continuar':'Pausar';document.querySelector('.jic-cargando').getAnimations({{subtree:true}}).forEach(a=>p?a.pause():a.play())}}</script></html>''')
