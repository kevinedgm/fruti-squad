# r07: movimiento humano. Sobre r06 añade: arco (la mano sube y baja, no solo gira), mano dominante
# (la de delante hace casi todo; la de atrás acompaña poco y con retraso), ritmo irregular,
# compresión breve en el choque y dedos con inercia (se quedan atrás al cerrar y latiguean al chocar).
import sys,os
from shapely.affinity import scale
exec(open('aplauso2.py').read().split('variantes=[]')[0].replace("out=sys.argv[1]; os.makedirs(out,exist_ok=True)","out='r07/variantes'; os.makedirs(out,exist_ok=True)"))
K=.84; S=lambda g:[scale(l,K,K,origin=(12,13.5)) for l in g]
FR=S(mano(.74,-18,2.6,3.2)); AT=S(mano(.66,14,-2.6,1.2,espejo=True))
tapa=silueta(FR).buffer(.9).simplify(.05)
dt='M'+'L'.join(f"{f(x)} {f(y)}" for x,y in list(tapa.exterior.coords)[:-1])+'Z'
vis=[l.difference(silueta(FR).buffer(1.5)) for l in AT]
IMP='M13.2 2.4l.3 2.2M16.6 3l-.8 2M19.4 5.2l-1.6 1.2'
OF,OA='14.1px 20.2px','8.2px 19.4px'
CL='cubic-bezier(.6,0,.9,.45)'; AB='cubic-bezier(.12,.6,.3,1)'
# (porcentaje, estado) ; estados: c=contacto, o=abierta(fracción), r=rebote
PLAN=[(0,'c'),(14,('o',1)),(29,'c'),(32,'r'),(45,('o',.78)),(58,'c'),(61,'r'),(73,('o',.6)),(86,'c'),(89,'r'),(100,'n')]
def mano_kf(sig,amp,arco,desfase):
    s=''
    for k,e in PLAN:
        k=min(100,k+desfase) if k not in (0,100) else k
        if e=='c': s+=f"{k}%{{transform:translate({-sig*.25:.2f}px,0) rotate({-sig*1.2}deg) scale(.97,1.02);animation-timing-function:{AB}}}"
        elif e=='r': s+=f"{k}%{{transform:rotate({sig*2*amp/20:.2f}deg);animation-timing-function:{AB}}}"
        elif e=='n': s+="100%{transform:none}"
        elif k==0 or e=='c0': pass
        else:
            x=e[1]; s+=f"{k}%{{transform:translate({sig*1.3*x*amp/20:.2f}px,{-arco*x:.2f}px) rotate({sig*amp*x:.1f}deg);animation-timing-function:{CL}}}"
    return s.replace(f"0%{{transform:translate({-sig*.25:.2f}px,0) rotate({-sig*1.2}deg) scale(.97,1.02)","0%{transform:none")
def dedo_kf(sig):  # inercia: al cerrar se quedan atrás (+), al chocar latiguean (-) y se asientan
    s='0%{transform:none}'
    for o,c in ((14,29),(45,58),(73,86)):
        s+=f"{o}%{{transform:rotate({sig*-3}deg)}}{c-4}%{{transform:rotate({sig*7}deg)}}{c+2}%{{transform:rotate({sig*-6}deg)}}{c+7}%{{transform:rotate({sig*1.5}deg)}}"
    return s+'100%{transform:none}'
def build(id,anim_):
    if not anim_:
        cuerpo=f'<path d="{d(vis)}"/><path d="{d(FR)}"/><path class="icono-{id}__impacto" d="{IMP}"/>'
        return svg(id,'D · dos manos',cuerpo)
    T='1.4s'
    def hand(lines,lado,tapa_=''):
        g=f'<g class="icono-{id}__{lado}">{tapa_}<path d="{d([lines[3]])}"/>'
        for i in range(3): g+=f'<path class="icono-{id}__{lado}-dedo{i+1}" d="{d([lines[i]])}"/>'
        return g+'</g>'
    cuerpo=hand(AT,'atras')+hand(FR,'frente',f'<path class="icono-{id}__tapa" d="{dt}"/>')+f'<path class="icono-{id}__impacto" d="{IMP}"/>'
    css=(f".icono-{id}__tapa{{fill:var(--icono-fondo,Canvas);stroke:none}}"
         f".icono-{id}__frente{{transform-box:view-box;transform-origin:{OF};animation:icono-{id}-frente {T} both}}"
         f".icono-{id}__atras{{transform-box:view-box;transform-origin:{OA};animation:icono-{id}-atras {T} both}}")
    for lado,sig in (('frente',1),('atras',-1)):
        for i in range(3):
            css+=f".icono-{id}__{lado}-dedo{i+1}{{transform-box:fill-box;transform-origin:50% 100%;animation:icono-{id}-dedos-{lado} {T} {i*.02:.2f}s both}}"
    css+=(f".icono-{id}__impacto{{transform-box:fill-box;transform-origin:30% 100%;animation:icono-{id}-impacto {T} both}}"
          f"@keyframes icono-{id}-frente{{{mano_kf(1,22,.9,0)}}}@keyframes icono-{id}-atras{{{mano_kf(-1,9,.3,1.5)}}}"
          f"@keyframes icono-{id}-dedos-frente{{{dedo_kf(1)}}}@keyframes icono-{id}-dedos-atras{{{dedo_kf(-1)}}}"
          f"@keyframes icono-{id}-impacto{{0%,28%{{opacity:0;transform:scale(.4)}}32%{{opacity:1;transform:scale(1)}}42%,57%{{opacity:0;transform:scale(1.15)}}61%{{opacity:1;transform:scale(1)}}71%,85%{{opacity:0;transform:scale(1.15)}}89%{{opacity:1;transform:scale(1.08)}}100%{{opacity:1;transform:none}}}}"
          f"@media (prefers-reduced-motion:reduce){{.icono-{id}__frente,.icono-{id}__atras,.icono-{id}__impacto"
          + ''.join(f",.icono-{id}__{l}-dedo{i+1}" for l in ('frente','atras') for i in range(3)) + "{animation:none}}")
    svg(id,'D · dos manos (animado)',cuerpo,css)
build('aplauso-d',False); build('aplauso-d-animado',True)
