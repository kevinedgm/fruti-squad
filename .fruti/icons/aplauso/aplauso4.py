# r05: aplauso por cuadros. Tres poses (abierta, media, choque) calculadas con oclusión real
# (la mano de atrás se recorta con la silueta de la de delante en CADA pose) y se alternan con steps.
import sys,os
from shapely.affinity import rotate,translate,scale
from shapely.geometry import box
exec(open('aplauso2.py').read().split('variantes=[]')[0].replace("out=sys.argv[1]; os.makedirs(out,exist_ok=True)","out='r05/variantes'; os.makedirs(out,exist_ok=True)"))
FR0=mano(.74,-18,2.6,3.2); AT0=mano(.66,14,-2.6,1.2,espejo=True)
WF,WA=(14.5,21.5),(7.5,20.5)   # muñecas (pivotes)
K=float(os.environ.get('K','0.84')) # encoge el conjunto para dejar sitio a la apertura
def pose(af,aa,dxf,dxa):
    fr=[translate(rotate(l,af,origin=WF),dxf,0) for l in FR0]
    at=[translate(rotate(l,aa,origin=WA),dxa,0) for l in AT0]
    vis=[l.difference(silueta(fr).buffer(1.5)) for l in at]
    g=[scale(l,K,K,origin=(12,13.5)) for l in fr+vis]
    return g
P={'abierta':pose(22,-22,1,-1),'media':pose(11,-11,.6,-.6),'choque':pose(0,0,0,0)}
for n,g in P.items():
    from shapely.ops import unary_union
    b=unary_union([x for x in g if not x.is_empty]).bounds; print(n,[round(v,1) for v in b])
imp=' '.join(f"M{f(12+(x-12)*K)} {f(13.5+(y-13.5)*K)}" for x,y in [])
IMP='M13.2 2.4l.3 2.2M16.6 3l-.8 2M19.4 5.2l-1.6 1.2'
# secuencia: 3 aplausos; cada cuadro 90 ms; el choque se sostiene 2 cuadros
SEQ='A M C C M A M C C M A M C C'.split()
def kf(letra):
    n=len(SEQ); s=''
    for i,c in enumerate(SEQ): s+=f"{f(i*100/n)}%{{opacity:{1 if c==letra else 0}}}"
    return s+f"100%{{opacity:{1 if letra=='C' else 0}}}"
def build(id,anim_):
    T=f"{len(SEQ)*0.09:.2f}s"
    piezas={'A':('abierta',P['abierta']),'M':('media',P['media']),'C':('choque',P['choque'])}
    cuerpo=''
    for L,(nom,g) in piezas.items():
        if not anim_ and L!='C': continue
        cuerpo+=f'<g class="icono-{id}__{nom}"><path d="{d(g)}"/></g>'
    cuerpo+=f'<path class="icono-{id}__impacto" d="{IMP}"/>'
    css=''
    if anim_:
        css=(f".icono-{id}__abierta{{opacity:0;animation:icono-{id}-abierta {T} step-end both}}"
             f".icono-{id}__media{{opacity:0;animation:icono-{id}-media {T} step-end both}}"
             f".icono-{id}__choque{{animation:icono-{id}-choque {T} step-end both}}"
             f".icono-{id}__impacto{{animation:icono-{id}-impacto {T} step-end both}}"
             f"@keyframes icono-{id}-abierta{{{kf('A')}}}@keyframes icono-{id}-media{{{kf('M')}}}"
             f"@keyframes icono-{id}-choque{{{kf('C')}}}@keyframes icono-{id}-impacto{{{kf('C')}}}"
             f"@media (prefers-reduced-motion:reduce){{.icono-{id}__abierta,.icono-{id}__media,.icono-{id}__choque,.icono-{id}__impacto{{animation:none}}}}")
    svg(id,'D · dos manos'+(' (animado)' if anim_ else ''),cuerpo,css)
build('aplauso-d',False); build('aplauso-d-animado',True)
