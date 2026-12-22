# r08 animado: forma de aplauso de perfil (aplauso7.py, pose p4) + movimiento humano de r07.
import os
os.environ.update(A='-30',P='14.8,13.8,3.8,3.2',R='1.55')
import aplauso7 as M
from shapely.affinity import rotate
import math
sf,lf,la=M.pose('rayas')
s0,l0=M.mano('rayas')
T=lambda g,dx,dy: M.translate(rotate(g,-30,origin=(0,0)),dx,dy)
la_full=[T(x,M.DX-M.OX,M.DY-M.OY) for x in l0]
tapa=sf.buffer(.9).simplify(.05)
dt='M'+'L'.join(f"{M.f(x)} {M.f(y)}" for x,y in list(tapa.exterior.coords)[:-1])+'Z'
def muñeca(dx,dy):
    a=math.radians(-30); x,y=0,6.5
    return f"{x*math.cos(a)-y*math.sin(a)+dx:.2f}px {x*math.sin(a)+y*math.cos(a)+dy:.2f}px"
OF=muñeca(M.DX,M.DY); OA=muñeca(M.DX-M.OX,M.DY-M.OY)
CL='cubic-bezier(.6,0,.9,.45)'; AB='cubic-bezier(.12,.6,.3,1)'
PLAN=[(14,1),(29,'c'),(32,'r'),(45,.78),(58,'c'),(61,'r'),(73,.6),(86,'c'),(89,'r')]
def kf(sig,amp,arco,desf):
    s=f"0%{{transform:none;animation-timing-function:{AB}}}"
    for k,e in PLAN:
        k=k+desf
        if e=='c': s+=f"{k}%{{transform:translate({-sig*.25:.2f}px,{.15:.2f}px) rotate({-sig*1.5}deg) scale(.97,1.02);animation-timing-function:{AB}}}"
        elif e=='r': s+=f"{k}%{{transform:rotate({sig*amp*.1:.2f}deg);animation-timing-function:{AB}}}"
        else: s+=f"{k}%{{transform:translate({sig*.9*e:.2f}px,{-arco*e:.2f}px) rotate({sig*amp*e:.1f}deg);animation-timing-function:{CL}}}"
    return s+"100%{transform:none}"
IMP=M.IMP
def build(id,anim_):
    if not anim_:
        return M.svg(id,f'<path d="{M.d(la)}"/><path d="{M.d(lf)}"/><path class="icono-{id}__impacto" d="{IMP}"/>')
    T_='1.4s'
    cuerpo=(f'<g class="icono-{id}__atras"><path d="{M.d(la_full)}"/></g>'
            f'<g class="icono-{id}__frente"><path class="icono-{id}__tapa" d="{dt}"/><path d="{M.d(lf)}"/></g>'
            f'<path class="icono-{id}__impacto" d="{IMP}"/>')
    css=(f".icono-{id}__tapa{{fill:var(--icono-fondo,Canvas);stroke:none}}"
         f".icono-{id}__frente{{transform-box:view-box;transform-origin:{OF};animation:icono-{id}-frente {T_} both}}"
         f".icono-{id}__atras{{transform-box:view-box;transform-origin:{OA};animation:icono-{id}-atras {T_} both}}"
         f".icono-{id}__impacto{{transform-box:fill-box;transform-origin:center;animation:icono-{id}-impacto {T_} both}}"
         f"@keyframes icono-{id}-frente{{{kf(1,19,.6,0)}}}@keyframes icono-{id}-atras{{{kf(-1,9,-.3,1.5)}}}"
         f"@keyframes icono-{id}-impacto{{0%,28%{{opacity:0;transform:scale(.5)}}32%{{opacity:1;transform:scale(1)}}42%,57%{{opacity:0;transform:scale(1.12)}}61%{{opacity:1;transform:scale(1)}}71%,85%{{opacity:0;transform:scale(1.12)}}89%{{opacity:1;transform:scale(1.06)}}100%{{opacity:1;transform:none}}}}"
         f"@media (prefers-reduced-motion:reduce){{.icono-{id}__frente,.icono-{id}__atras,.icono-{id}__impacto{{animation:none}}}}")
    M.svg(id,cuerpo,css)
for p in __import__('glob').glob('r08/variantes/*.svg'): os.remove(p)
build('aplauso-d',False); build('aplauso-d-animado',True)
