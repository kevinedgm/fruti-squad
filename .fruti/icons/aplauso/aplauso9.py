# r09: palmas redibujadas a mano con curvas (no uniones de cápsulas). Mano de perfil, palma a la izquierda,
# muñeca en (0,0), dedos hacia arriba. Variantes difieren en UNA decisión: cómo se dicen los dedos.
import os,sys,math
from svgpathtools import parse_path
from shapely.geometry import LineString,Polygon
from shapely.ops import unary_union
from shapely.affinity import rotate,translate,scale
f=lambda v: ('%.2f'%v).rstrip('0').rstrip('.')
OUT='r09/variantes'
def L(dstr):
    p=parse_path(dstr); pts=[]
    for s in p:
        k=max(3,int(s.length()*4)); pts+=[(s.point(t/k).real,s.point(t/k).imag) for t in range(k)]
    pts.append((p[-1].end.real,p[-1].end.imag)); return LineString(pts)
# contorno: dorso (derecha) recto, punta redonda, palma con pulgar que se despega
CONT=("M3.6 1V-7.4C3.6-11.6 2-13.6-.1-13.6C-2.2-13.6-3.7-11.9-3.7-9.6V-6.2"
      "C-4.8-6.9-5.9-6.5-6-5.6C-6.1-4.7-5.3-3.6-3.7-2.2V1")
VAR={
 'h':('rayas',  ["M-1.3-13V-9","M1.3-13.2V-8.8"]),
 'i':('puntas', ["M-3.4-9.6C-3.4-11.2-2.2-12-1-12C.4-12 1.6-11 1.9-9.4","M-3.4-7.6C-3.2-9.2-2-9.9-.8-9.8C.6-9.7 1.6-8.7 1.8-7.4"]),
 'j':('nudillo',["M-3.4-6.6C-2.4-5.8-1.2-5.6 0-5.9"]),
}
def silueta(dstr):
    l=L(dstr); c=list(l.coords); return Polygon(c+[c[0]]).buffer(0)
def colocar(g,ang,dx,dy,k): return translate(rotate(scale(g,k,k,origin=(0,0)),ang,origin=(0,0)),dx,dy)
POSE=dict(k=float(os.environ.get('K','.85')),ang=float(os.environ.get('A','-24')),fr=tuple(map(float,os.environ.get('FR','16,20').split(','))),at=tuple(map(float,os.environ.get('AT','10,18.6').split(','))))
def hand(vk,pos):
    k,a=POSE['k'],POSE['ang']; dx,dy=pos
    lines=[L(CONT)]+[L(x) for x in VAR[vk][1]]
    return colocar(silueta(CONT),a,dx,dy,k),[colocar(x,a,dx,dy,k) for x in lines]
def d(ls):
    out=''
    for g in ls:
        gs=[g] if g.geom_type=='LineString' else [x for x in getattr(g,'geoms',[]) if x.geom_type=='LineString']
        for x in gs:
            if x.length<.45: continue
            out+='M'+'L'.join(f"{f(a)} {f(b)}" for a,b in x.simplify(.04).coords)
    return out
IMP=os.environ.get('IMP','M3.4 3.4l1.2 1.3M1.8 7l1.7.2M7 1.6l.1 1.7M16.4 4.2l-.6 1.8M19.4 6.4l-1.6 1')
def svg(id,cuerpo,css=''):
    st=f".icono-{id}{{stroke-width:var(--icono-trazo,1.5)}}.icono-{id}__impacto{{stroke:var(--icono-acento,currentColor)}}"+css
    os.makedirs(OUT,exist_ok=True)
    open(f"{OUT}/{id}.svg",'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" class="icono icono-{id}" aria-hidden="true"><style>{st}</style>{cuerpo}</svg>\n')
def estatico(vk):
    sf,lf=hand(vk,POSE['fr']); sa,la=hand(vk,POSE['at'])
    la=[x.difference(sf.buffer(1.45)) for x in la]
    return sf,lf,la
if __name__=='__main__':
    for vk in VAR:
        sf,lf,la=estatico(vk)
        print(vk,[round(v,1) for v in unary_union(lf+[x for x in la if not x.is_empty]).bounds])
        svg(f'aplauso-{vk}',f'<path d="{d(la)}"/><path d="{d(lf)}"/><path class="icono-aplauso-{vk}__impacto" d="{IMP}"/>')
