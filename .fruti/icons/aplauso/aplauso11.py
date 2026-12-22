# r11: corrige la geometría según el análisis: palma ancha que se estrecha en la muñeca, cuatro yemas
# escalonadas (borde superior festoneado), pulgar como apéndice propio en ángulo, y mano de atrás ESPEJADA.
import os
from shapely.geometry import LineString,Polygon,Point
from shapely.ops import unary_union
from shapely.affinity import rotate,translate,scale
import aplauso9 as M
M.OUT='r11/variantes'
E=lambda k,d: float(os.environ.get(k,d))
def mano(espejo=False):
    r=E('R',1.3); xs=[-2.7,-.6,1.5,3.5]; tops=[-9.4,-10.6,-10.1,-8.6]
    dedos=[LineString([(x,-2),(x,t+r)]).buffer(r,24) for x,t in zip(xs,tops)]
    palma=Polygon([(-3.9,-3),(4.7,-3),(4,2.6),(2.6,6.5),(-2.3,6.5),(-3.4,2.2)])
    pulgar=LineString([(-2.9,1.6),(-6.1,-2.9)]).buffer(E('RP',1.35),24)
    sil=unary_union(dedos+[palma,pulgar]).buffer(.15).buffer(-.15)
    cont=sil.exterior.difference(Polygon([(-9,6.2),(9,6.2),(9,9),(-9,9)]))
    seps=[]
    for a,b in zip(xs,xs[1:]):
        x=(a+b)/2; v=LineString([(x,-14),(x,0)]).intersection(sil)
        y0=v.bounds[1]; seps.append(LineString([(x,y0+.35),(x,y0+E('S',1.9))]))
    pliegue=LineString([(-3.2,-.6),(-1.8,1.2)])
    g=[cont]+seps+[pliegue]
    if espejo: sil=scale(sil,-1,1,origin=(0,0)); g=[scale(x,-1,1,origin=(0,0)) for x in g]
    return sil,g
def poner(geo,ang,dx,dy,k): return translate(rotate(scale(geo,k,k,origin=(0,0)),ang,origin=(0,0)),dx,dy)
K=E('K',.8); A=E('A',-26); FR=(E('FX',15.6),E('FY',19.6)); AT=(E('AX',10.4),E('AY',17.4))
def pose():
    s,g=mano(); sb,gb=mano(espejo=os.environ.get('ESP','1')=='1')
    sf=poner(s,A,*FR,K); lf=[poner(x,A,*FR,K) for x in g]
    la_full=[poner(x,A+E('AB',4),*AT,K) for x in gb]
    la=[x.difference(sf.buffer(1.45)) for x in la_full]
    return sf,lf,la,la_full
if __name__=='__main__':
    sf,lf,la,_=pose()
    print([round(v,1) for v in unary_union(lf+[x for x in la if not x.is_empty]).bounds])
    n=os.environ.get('N','k')
    M.svg(f'aplauso-{n}',f'<path d="{M.d(la)}"/><path d="{M.d(lf)}"/><path class="icono-aplauso-{n}__impacto" d="{M.IMP}"/>')
