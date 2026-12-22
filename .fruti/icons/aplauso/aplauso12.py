# r12: estilo sólido (como el emoji). Geometría de r11 (kb): palma ancha, yemas escalonadas, pulgar propio,
# mano de atrás espejada. Los detalles son CORTES en la masa; la separación entre manos es un hueco.
import os
os.environ.update(K='.82',FX='15.5',FY='16.7',AX='10.1',AY='13.7')
from shapely.geometry import LineString
from shapely.ops import unary_union
import aplauso11 as H, aplauso9 as M
M.OUT='r12/variantes'
G=float(os.environ.get('GAP','1.1')); C=float(os.environ.get('CORTE','.42'))
s,g=H.mano(); sb,gb=H.mano(espejo=True)
P=lambda x,ang,pos: H.poner(x,ang,*pos,H.K)
SF=P(s.buffer(-.55).buffer(.55),H.A,H.FR); SB=P(sb.buffer(-.55).buffer(.55),H.A+4,H.AT)
cortes_f=unary_union([P(x,H.A,H.FR).buffer(C) for x in g[1:]])
cortes_b=unary_union([P(x,H.A+4,H.AT).buffer(C) for x in gb[1:]])
frente=SF.difference(cortes_f)
atras_entera=SB.difference(cortes_b)
atras=atras_entera.difference(SF.buffer(G))
def dp(geo):
    gs=[geo] if geo.geom_type=='Polygon' else [x for x in geo.geoms if x.geom_type=='Polygon']
    out=''
    for p in gs:
        if p.area<.3: continue
        for ring in [p.exterior]+list(p.interiors):
            c=list(ring.simplify(.04).coords)[:-1]; out+='M'+'L'.join(f"{M.f(a)} {M.f(b)}" for a,b in c)+'Z'
    return out
tapa=SF.buffer(G)
IMP=M.IMP
from shapely.geometry import Point
OF='%.2fpx %.2fpx'%P(Point(0,6.5),H.A,H.FR).coords[0]; OA='%.2fpx %.2fpx'%P(Point(0,6.5),H.A+4,H.AT).coords[0]
CL='cubic-bezier(.6,0,.9,.45)'; AB='cubic-bezier(.12,.6,.3,1)'
PLAN=[(14,1),(29,'c'),(32,'r'),(45,.78),(58,'c'),(61,'r'),(73,.6),(86,'c'),(89,'r')]
def kf(sig,amp,arco,desf):
    s=f"0%{{transform:none;animation-timing-function:{AB}}}"
    for k,e in PLAN:
        k=k+desf
        if e=='c': s+=f"{k}%{{transform:translate({-sig*.25:.2f}px,.15px) rotate({-sig*1.5}deg) scale(.97,1.02);animation-timing-function:{AB}}}"
        elif e=='r': s+=f"{k}%{{transform:rotate({sig*amp*.1:.2f}deg);animation-timing-function:{AB}}}"
        else: s+=f"{k}%{{transform:translate({sig*.9*e:.2f}px,{-arco*e:.2f}px) rotate({sig*amp*e:.1f}deg);animation-timing-function:{CL}}}"
    return s+"100%{transform:none}"
def animado(id,op):
    T='1.4s'
    cuerpo=(f'<g class="icono-{id}__atras"><path fill="currentColor" stroke="none"{op} d="{dp(atras_entera)}"/></g>'
            f'<g class="icono-{id}__frente"><path class="icono-{id}__tapa" d="{dp(tapa)}"/><path fill="currentColor" stroke="none" d="{dp(frente)}"/></g>'
            f'<path class="icono-{id}__impacto" d="{IMP}"/>')
    css=(f".icono-{id}__tapa{{fill:var(--icono-fondo,Canvas);stroke:none}}"
         f".icono-{id}__frente{{transform-box:view-box;transform-origin:{OF};animation:icono-{id}-frente {T} both}}"
         f".icono-{id}__atras{{transform-box:view-box;transform-origin:{OA};animation:icono-{id}-atras {T} both}}"
         f".icono-{id}__impacto{{transform-box:fill-box;transform-origin:center;animation:icono-{id}-impacto {T} both}}"
         f"@keyframes icono-{id}-frente{{{kf(1,20,.6,0)}}}@keyframes icono-{id}-atras{{{kf(-1,9,-.3,1.5)}}}"
         f"@keyframes icono-{id}-impacto{{0%,28%{{opacity:0;transform:scale(.5)}}32%{{opacity:1;transform:scale(1)}}42%,57%{{opacity:0;transform:scale(1.12)}}61%{{opacity:1;transform:scale(1)}}71%,85%{{opacity:0;transform:scale(1.12)}}89%{{opacity:1;transform:scale(1.06)}}100%{{opacity:1;transform:none}}}}"
         f"@media (prefers-reduced-motion:reduce){{.icono-{id}__frente,.icono-{id}__atras,.icono-{id}__impacto{{animation:none}}}}")
    M.svg(id,cuerpo,css)
if __name__=='__main__':
    print([round(v,1) for v in unary_union([frente,atras]).bounds])
    for n,op in (('s1',''),('s2',' fill-opacity=".5"')):
        animado(f'aplauso-{n}-animado',op); M.svg(f'aplauso-{n}',f'<path fill="currentColor" stroke="none"{op} d="{dp(atras)}"/><path fill="currentColor" stroke="none" d="{dp(frente)}"/><path class="icono-aplauso-{n}__impacto" d="{IMP}"/>')
