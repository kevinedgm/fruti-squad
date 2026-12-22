# Aplauso derivado del icono «hand» de Lucide (ISC). Geometría: muestreo de los trazos, rotación/escala y oclusión con shapely.
import sys,os
from svgpathtools import parse_path
from shapely.geometry import LineString,Polygon,MultiLineString
from shapely.ops import unary_union,polygonize
from shapely.affinity import rotate,scale,translate
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
f=lambda v: ('%.2f'%v).rstrip('0').rstrip('.')
HAND=["M18 11V6a2 2 0 0 0-2-2 2 2 0 0 0-2 2","M14 10V4a2 2 0 0 0-2-2 2 2 0 0 0-2 2v2","M10 10.5V6a2 2 0 0 0-2-2 2 2 0 0 0-2 2v8",
      "M18 8a2 2 0 1 1 4 0v6a8 8 0 0 1-8 8h-2c-2.8 0-4.5-.86-5.99-2.34l-3.6-3.6a2 2 0 0 1 2.83-2.82L7 15"]
def lineas(d,n=40):
    p=parse_path(d); pts=[]
    for seg in p:
        k=max(2,int(seg.length()*3)); pts+= [(seg.point(t/k).real,seg.point(t/k).imag) for t in range(k)]
    pts.append((p[-1].end.real,p[-1].end.imag)); return LineString(pts)
BASE=[lineas(d) for d in HAND]
def mano(s,ang,dx,dy,espejo=False):
    g=[]
    for l in BASE:
        if espejo: l=scale(l,-1,1,origin=(12,12))
        g.append(translate(rotate(scale(l,s,s,origin=(12,12)),ang,origin=(12,12)),dx,dy))
    return g
def silueta(ls):
    u=unary_union([l.buffer(0.75) for l in ls])
    polys=[u] if u.geom_type=='Polygon' else list(u.geoms)
    return unary_union([Polygon(p.exterior) for p in polys])
def d(ls):
    s=''
    for l in ls:
        gs=[l] if l.geom_type=='LineString' else [g for g in getattr(l,'geoms',[]) if g.geom_type=='LineString']
        for g in gs:
            if g.length<0.5: continue
            c=list(g.simplify(0.06).coords); s+='M'+'L'.join(f"{f(x)} {f(y)}" for x,y in c)
    return s
def svg(id,nombre,cuerpo,css=''):
    st=f".icono-{id}{{stroke-width:var(--icono-trazo,1.5)}}.icono-{id}__impacto{{stroke:var(--icono-acento,currentColor)}}"+css
    open(f"{out}/{id}.svg",'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" class="icono icono-{id}" aria-hidden="true" data-nombre="{nombre}"><style>{st}</style>{cuerpo}</svg>\n')
def anim(id,o_atras,o_frente):
    # Dos aplausos seguidos: abrir-chocar-abrir-chocar (0.9 s) y el impacto destella en cada choque. Una vez por clic.
    D='.9s'
    return (f".icono-{id}__atras{{transform-box:view-box;transform-origin:{o_atras};animation:icono-{id}-atras {D} ease-in-out both}}"
            f".icono-{id}__frente{{transform-box:view-box;transform-origin:{o_frente};animation:icono-{id}-frente {D} ease-in-out both}}"
            f".icono-{id}__impacto{{transform-box:fill-box;transform-origin:50% 100%;animation:icono-{id}-impacto {D} ease-out both}}"
            f"@keyframes icono-{id}-atras{{0%{{transform:rotate(-16deg)}}30%{{transform:none}}55%{{transform:rotate(-14deg)}}82%,100%{{transform:none}}}}"
            f"@keyframes icono-{id}-frente{{0%{{transform:rotate(16deg)}}30%{{transform:none}}55%{{transform:rotate(14deg)}}82%,100%{{transform:none}}}}"
            f"@keyframes icono-{id}-impacto{{0%,26%{{opacity:0;transform:scale(.3)}}36%{{opacity:1;transform:scale(.8)}}52%,78%{{opacity:0;transform:scale(.5)}}90%{{opacity:1;transform:scale(1.08)}}100%{{opacity:1;transform:none}}}}"
            f"@media (prefers-reduced-motion:reduce){{.icono-{id}__atras,.icono-{id}__frente,.icono-{id}__impacto{{animation:none}}}}")
def pieza(c,ls,cls): return f'<g class="{cls}"><path d="{d(ls)}"/></g>' if ls else ''
variantes=[]
# D · dos manos de Lucide superpuestas (la de atrás espejada), impacto arriba
fr=mano(.74,-18,2.6,3.2); at=mano(.66,14,-2.6,1.2,espejo=True)
sil=silueta(fr).buffer(1.5)
at_vis=[l.difference(sil) for l in at]
variantes.append(('d','D · dos manos (base Lucide)',fr,at_vis,'M13.2 1.6l.3 2.2M16.6 2.2l-.8 2M19.6 4.4l-1.6 1.2','8px 20px','14px 21px'))
# E · una mano de Lucide inclinada con arcos de impacto
fr=mano(.8,-20,-1.6,2.6)
variantes.append(('e','E · una mano (base Lucide)',fr,[], 'M18.4 2.2a7 7 0 0 1 2.4 3.6M16.4 3.4a5 5 0 0 1 1.6 2.4','10px 21px','10px 21px'))
for v,n,fr,at,imp,oa,of in variantes:
    for suf,css in (('',False),('-animado',True)):
        id=f'aplauso-{v}{suf}'
        cuerpo=pieza(None,at,f'icono-{id}__atras')+pieza(None,fr,f'icono-{id}__frente')+f'<path class="icono-{id}__impacto" d="{imp}"/>'
        svg(id,n+(' (animado)' if css else ''),cuerpo,anim(id,oa,of) if css else '')
