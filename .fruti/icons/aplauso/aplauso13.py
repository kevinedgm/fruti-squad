# r13: método nuevo de Picto aplicado al aplauso.
# 1) anatomía: cada dedo es un lazo propio apilado; pulgar como apéndice en ángulo; antebrazo que sale del cuadro.
# 2) lo que queda detrás se corta con HUECO (la línea se interrumpe), sin rellenos de fondo.
# 3) composición: mano A delante (pulgar arriba), mano B detrás y espejada; todo girado en diagonal.
import os,sys,json
from shapely.geometry import LineString,Polygon,box,Point
from shapely.ops import unary_union
from shapely.affinity import rotate,translate,scale
E=lambda k,d: float(os.environ.get(k,d))
f=lambda v: ('%.2f'%v).rstrip('0').rstrip('.')
R=E('R',1.0)
def dedo(y,L):
    sh=LineString([(0,y),(L,y)]).buffer(R,32)
    ln=sh.exterior.difference(box(-20,-20,0.35,20))
    return sh,ln
def mano(flip=False):
    sp=E('SP',2.7); n=int(E('ND',3)); ys=[i*sp for i in range(n)]
    Ls=[E('L0',7.0),E('L1',7.8),E('L2',7.2),E('L3',6.2)][:n]; yb=ys[-1]
    capas=[]                       # (polígono para tapar, línea) de atrás hacia delante
    palma=Polygon([(0.6,-R),(-3.6,-R-.1),(-11,-R+1.3),(-11,yb+R+1.4),(-3.6,yb+R+1.1),(0.6,yb+R)])
    top=LineString([(0.4,-R),(-1.5,-R-.25),(-3.6,-R-.1),(-11,-R+1.6)])
    bot=LineString([(0.4,yb+R),(-1.6,yb+R+1.2),(-3.6,yb+R+1.2),(-11,yb+R+.9)])
    capas.append((palma,unary_union([top,bot])))
    for y,L in sorted(zip(ys,Ls),key=lambda t:-t[0]):   # meñique atrás … índice delante
        capas.append(dedo(y,L))
    pul=LineString([(E('PX0',-1.6),-R+.6),(E('PX1',2.4),E('PY',-R-3.6))]).buffer(E('RP',1.4),32)
    pl=pul.exterior.difference(Polygon([(-4,-R-.15),(1.6,-R),(1.6,4),(-4,4)]))
    if not flip: capas.append((pul,pl))   # la mano espejada tiene el pulgar oculto detrás
    if flip: capas=[(scale(a,1,-1,origin=(0,0)),scale(b,1,-1,origin=(0,0))) for a,b in capas]
    return capas
def T(g,ang,dx,dy,k): return translate(rotate(scale(g,k,k,origin=(0,0)),ang,origin=(0,0)),dx,dy)
K=E('K',.92); ANG=E('A',-38)
A_=(E('AX',10.6),E('AY',15.8)); B_=(E('BX',9.6),E('BY',11.4))
G=E('GAP',1.15)
def escena():
    capB=[(T(a,ANG+E('DB',-6),*B_,K),T(b,ANG+E('DB',-6),*B_,K)) for a,b in mano(flip=os.environ.get('FB','1')=='1')]
    capA=[(T(a,ANG,*A_,K),T(b,ANG,*A_,K)) for a,b in mano(flip=os.environ.get('FA','0')=='1')]
    capas=capB+capA
    out=[]
    for i,(p,l) in enumerate(capas):
        delante=[q for q,_ in capas[i+1:]]
        if delante: l=l.difference(unary_union(delante).buffer(G*.5)) if False else l.difference(unary_union([q.buffer(G*0.0) for q in delante]).buffer(G))
        out.append(l)
    return capA,capB,out
def d(ls):
    s=''
    for g in ls:
        gs=[g] if g.geom_type=='LineString' else [x for x in getattr(g,'geoms',[]) if x.geom_type=='LineString']
        for x in gs:
            if x.length<.5: continue
            s+='M'+'L'.join(f"{f(a)} {f(b)}" for a,b in x.simplify(.03).coords)
    return s
IMP=os.environ.get('IMP','M17.4 2.6l-.5 2.2M20.6 4.2l-1.8 1.4M21.6 8l-2.3.2')
def svg(path,id,cuerpo,css=''):
    st=f".picto-{id}{{stroke-width:var(--picto-stroke,1.5)}}.picto-{id}__impacto{{stroke:var(--picto-accent,currentColor)}}"+css
    open(path,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" class="picto-icon picto-{id}" aria-hidden="true"><style>{st}</style>{cuerpo}</svg>\n')
if __name__=='__main__':
    capA,capB,out=escena()
    clip=box(0,0,24,24)
    out=[x.intersection(clip) for x in out]
    print([round(v,1) for v in unary_union(out).bounds])
    n=os.environ.get('N','aplauso')
    svg(f"r13/{n}.svg",n,f'<path d="{d(out)}"/><path class="picto-{n}__impacto" d="{IMP}"/>')
