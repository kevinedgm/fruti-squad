# r08: nueva forma tomada de las CUALIDADES de la referencia del usuario (emoji de aplauso): manos de perfil,
# dedos juntos, inclinadas, una delante y otra asomando detrás, impacto a ambos lados. Dibujo propio en línea.
import os,sys
from shapely.geometry import box,Point,LineString,Polygon
from shapely.ops import unary_union
from shapely.affinity import rotate,translate,scale
f=lambda v: ('%.2f'%v).rstrip('0').rstrip('.')
OUT='r08/variantes'; os.makedirs(OUT,exist_ok=True)
W=float(os.environ.get('W','4.3'))
def mano(dedos):
    r=float(os.environ.get('R','1.4')); xs=(-2*r,0,2*r); tops=[float(v) for v in os.environ.get('T','-4.6,-5.6,-5').split(',')]
    L=float(os.environ.get('L','6.5'))
    dd=[LineString([(x,tp+r),(x,0)]).buffer(r,24) for x,tp in zip(xs,tops)]
    palma=box(-3*r,-1,3*r,L)
    pul=LineString([(-3*r+.2,3.4),(-3*r-2,.6)]).buffer(1.15,24)
    sil=unary_union(dd+[palma,pul]).simplify(.03)
    borde=sil.exterior.difference(box(-9,L-.3,9,L+5))
    det=[LineString([(x,tops[0 if x<0 else 1]+r+ (1.6 if x<0 else 1.6)),(x,1.6)]) for x in (-r,r)] if dedos=='rayas' else []
    return sil,[borde]+det
DX,DY,OX,OY=[float(v) for v in os.environ.get('P','14,12.6,3.4,2.2').split(',')]
def pose(dedos,ang=float(os.environ.get('A','-32'))):
    s,l=mano(dedos)
    T=lambda g,dx,dy: translate(rotate(g,ang,origin=(0,0)),dx,dy)
    sf,lf=T(s,DX,DY),[T(x,DX,DY) for x in l]
    sa,la=T(s,DX-OX,DY-OY),[T(x,DX-OX,DY-OY) for x in l]
    la=[x.difference(sf.buffer(1.4)) for x in la]
    return sf,lf,la
def d(ls):
    out=''
    for g in ls:
        gs=[g] if g.geom_type=='LineString' else [x for x in getattr(g,'geoms',[]) if x.geom_type=='LineString']
        for x in gs:
            if x.length<.5: continue
            out+='M'+'L'.join(f"{f(a)} {f(b)}" for a,b in x.simplify(.05).coords)
    return out
IMP='M4.6 4.2l1.3 1.6M3 7.4l1.9.5M8.4 2.6l.2 2M17.6 3.4l-.7 1.9M20.4 5.6l-1.7 1.1'
def svg(id,cuerpo,css=''):
    st=f".icono-{id}{{stroke-width:var(--icono-trazo,1.5)}}.icono-{id}__impacto{{stroke:var(--icono-acento,currentColor)}}"+css
    open(f"{OUT}/{id}.svg",'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" class="icono icono-{id}" aria-hidden="true"><style>{st}</style>{cuerpo}</svg>\n')
if __name__=='__main__':
    for v,dd in (('f','rayas'),('g','puntas')):
        sf,lf,la=pose(dd)
        from shapely.ops import unary_union as U
        print(v,[round(x,1) for x in U(lf+[x for x in la if not x.is_empty]).bounds])
        svg(f'aplauso-{v}',f'<path d="{d(la)}"/><path d="{d(lf)}"/><path class="icono-aplauso-{v}__impacto" d="{IMP}"/>')
