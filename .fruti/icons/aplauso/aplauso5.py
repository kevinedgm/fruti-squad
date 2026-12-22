# r06: movimiento continuo (interpolado) y orgánico. La mano de delante lleva un relleno «tapa» del color
# del fondo (--icono-fondo, respaldo Canvas) que oculta a la de atrás en cualquier posición intermedia.
import sys,os
from shapely.affinity import scale
exec(open('aplauso2.py').read().split('variantes=[]')[0].replace("out=sys.argv[1]; os.makedirs(out,exist_ok=True)","out='r06/variantes'; os.makedirs(out,exist_ok=True)"))
K=.84; S=lambda g:[scale(l,K,K,origin=(12,13.5)) for l in g]
FR=S(mano(.74,-18,2.6,3.2)); AT=S(mano(.66,14,-2.6,1.2,espejo=True))
tapa=silueta(FR).buffer(.9).simplify(.05)
dt='M'+'L'.join(f"{f(x)} {f(y)}" for x,y in list(tapa.exterior.coords)[:-1])+'Z'
vis=[l.difference(silueta(FR).buffer(1.5)) for l in AT]   # versión estática: recorte geométrico
IMP='M13.2 2.4l.3 2.2M16.6 3l-.8 2M19.4 5.2l-1.6 1.2'
OF,OA='14.1px 20.2px','8.2px 19.4px'
def mov(sig,a):  # cerrado → abre (anticipación) → 3 choques con amplitud decreciente → reposo
    cl='cubic-bezier(.55,0,.85,.4)'; ab='cubic-bezier(.15,.6,.35,1)'
    o=lambda k,x: f"{k}%{{transform:translate({sig*x*.05:.2f}px,0) rotate({sig*x}deg);animation-timing-function:{cl}}}"
    c=lambda k: f"{k}%{{transform:none;animation-timing-function:{ab}}}"
    r=lambda k,x: f"{k}%{{transform:rotate({-sig*x}deg);animation-timing-function:{ab}}}"
    return c(0)+o(16,a)+c(31)+r(34,2)+o(47,a*.8)+c(62)+r(65,1.6)+o(77,a*.65)+c(91)+r(94,1.2)+"100%{transform:none}"
def build(id,anim_):
    if anim_:
        cuerpo=(f'<g class="icono-{id}__atras"><path d="{d(AT)}"/></g>'
                f'<g class="icono-{id}__frente"><path class="icono-{id}__tapa" d="{dt}"/><path d="{d(FR)}"/></g>')
    else:
        cuerpo=f'<path d="{d(vis)}"/><path d="{d(FR)}"/>'
    cuerpo+=f'<path class="icono-{id}__impacto" d="{IMP}"/>'
    css=''
    if anim_:
        T='1.3s'
        css=(f".icono-{id}__tapa{{fill:var(--icono-fondo,Canvas);stroke:none}}"
             f".icono-{id}__frente{{transform-box:view-box;transform-origin:{OF};animation:icono-{id}-frente {T} both}}"
             f".icono-{id}__atras{{transform-box:view-box;transform-origin:{OA};animation:icono-{id}-atras {T} both}}"
             f".icono-{id}__impacto{{transform-box:fill-box;transform-origin:30% 100%;animation:icono-{id}-impacto {T} both}}"
             f"@keyframes icono-{id}-frente{{{mov(1,20)}}}@keyframes icono-{id}-atras{{{mov(-1,20)}}}"
             f"@keyframes icono-{id}-impacto{{0%,29%{{opacity:0;transform:scale(.4)}}34%{{opacity:1;transform:scale(1)}}44%,60%{{opacity:0;transform:scale(1.15)}}65%{{opacity:1;transform:scale(1)}}75%,89%{{opacity:0;transform:scale(1.15)}}94%{{opacity:1;transform:scale(1.08)}}100%{{opacity:1;transform:none}}}}"
             f"@media (prefers-reduced-motion:reduce){{.icono-{id}__frente,.icono-{id}__atras,.icono-{id}__impacto{{animation:none}}}}")
    svg(id,'D · dos manos'+(' (animado)' if anim_ else ''),cuerpo,css)
build('aplauso-d',False); build('aplauso-d-animado',True)
