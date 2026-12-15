import sys,os
from shapely.geometry import Polygon,Point,LineString
from shapely.affinity import rotate,translate
from shapely.ops import split
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
f=lambda v: ('%.2f'%v).rstrip('0').rstrip('.')
S=5.5/12
def cap_poly(cx,yt,h=10,ht=1.6):
    hb=ht+S*h; return Polygon([(cx-ht,yt),(cx+ht,yt),(cx+hb,yt+h),(cx-hb,yt+h)])
def d(g):
    gs=[g] if g.geom_type=='Polygon' else list(g.geoms)
    s=''
    for p in gs:
        for ring in [p.exterior,*p.interiors]:
            c=list(ring.coords)[:-1]; s+='M'+'L'.join(f"{f(x)} {f(y)}" for x,y in c)+'Z'
    return s
def ventana(cx,yt,h=10,r=2.3): return Point(cx,yt+h*0.6).buffer(r,32)
def llama(cx,yt,w,h):
    a=w/2; return f"M{f(cx-a)} {f(yt)}H{f(cx+a)}C{f(cx+a)} {f(yt+h*.47)} {f(cx+a*.5)} {f(yt+h*.8)} {f(cx)} {f(yt+h)}C{f(cx-a*.5)} {f(yt+h*.8)} {f(cx-a)} {f(yt+h*.47)} {f(cx-a)} {f(yt)}Z"
def rect(x,y,w,h): return f"M{f(x)} {f(y)}H{f(x+w)}V{f(y+h)}H{f(x)}Z"
def svg(id,nombre,macizo,acento='',error=''):
    st=(f".icono-{id}{{stroke-width:var(--icono-trazo,1)}}.icono-{id}__macizo{{fill:currentColor;fill-rule:evenodd}}")
    body=f'<path class="icono-{id}__macizo" d="{macizo}"/>'
    if acento:
        st+=f".icono-{id}__acento{{fill:var(--icono-acento,currentColor);stroke:var(--icono-acento,currentColor)}}"; body+=f'<path class="icono-{id}__acento" d="{acento}"/>'
    if error:
        st+=f".icono-{id}__error{{fill:var(--icono-error,currentColor);stroke:var(--icono-error,currentColor);fill-rule:evenodd}}"; body+=f'<path class="icono-{id}__error" d="{error}"/>'
    open(f"{out}/{id}.svg",'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" class="icono icono-{id}" aria-hidden="true" data-nombre="{nombre}"><style>{st}</style>{body}</svg>\n')
pad=rect(5,20,14,2)
# ---- A: posición y llama (la cápsula sube según el estado)
c=lambda yt: cap_poly(12,yt).difference(ventana(12,yt))
svg('estado-a1','A · apagado',d(c(7))+pad)
svg('estado-a2','A · despegando',d(c(3))+pad,llama(12,15.5,5,2.4))
svg('estado-a3','A · activo',d(c(2)),llama(12,14.5,7,8))
# falló: cápsula partida en diagonal sobre la plataforma
full=cap_poly(12,7); cut=LineString([(4,15),(20,9)])
parts=sorted(split(full,cut).geoms,key=lambda g:g.centroid.y)
gap=cut.buffer(1.25,cap_style=2)
top=translate(parts[0].difference(gap),-0.8,-0.8); bot=parts[1].difference(gap)
svg('estado-a4','A · falló',d(bot)+pad,error=d(top))
# ---- B: nivel de llenado (la cápsula no se mueve)
cp=cap_poly(12,4,h=14,ht=1.8); hueco=cp.buffer(-2.2,join_style=2)
anillo=cp.difference(hueco)
svg('estado-b1','B · apagado',d(anillo))
nivel=hueco.buffer(-1.25,join_style=2).intersection(Polygon([(0,13),(24,13),(24,24),(0,24)]))
svg('estado-b2','B · despegando',d(anillo),d(nivel))
solido=cp.difference(Point(12,4+14*0.6).buffer(2.6,32))
svg('estado-b3','B · activo',d(solido),llama(12,20.5,5,2.6))
x=LineString([(9.3,11),(14.7,16)]).union(LineString([(14.7,11),(9.3,16)])).buffer(0.9,cap_style=2)
svg('estado-b4','B · falló',d(anillo),error=d(x))
# ---- C: la nave del logo (silueta chica) y la llama cuenta el estado
from shapely.ops import unary_union
def nave(cx=12):
    capv=Polygon([(cx-1,1.5),(cx+1,1.5),(cx+3.75,7.5),(cx-3.75,7.5)]).difference(Point(cx,5.3).buffer(1.25,32))
    cuerpo=Polygon([(cx-3.75,10),(cx+3.75,10),(cx+3.75,17),(cx-3.75,17)])
    al=Polygon([(cx-3.75,13.5),(cx-6,15.75),(cx-6,18.25),(cx-3.75,17.25)]); ar=Polygon([(cx+3.75,13.5),(cx+6,15.75),(cx+6,18.25),(cx+3.75,17.25)])
    return [capv,unary_union([cuerpo,al,ar])]
def dd(gs): return ''.join(d(g) for g in gs)
svg('estado-c1','C · apagado',dd(nave()))
svg('estado-c2','C · despegando',dd(nave()),llama(12,19.5,3.4,2))
svg('estado-c3','C · activo',dd(nave()),llama(12,19.5,5.6,3.5))
inclinada=[rotate(g,28,origin=(12,12)) for g in nave()]
svg('estado-c4','C · falló',dd(inclinada[1:]),error=d(inclinada[0]))
# ---- D: la nave del logo + posición (ronda 2)
def nave_k(top,k=0.65,cx=12):
    ch=6*k; cap=Polygon([(cx-1*k,top),(cx+1*k,top),(cx+3.75*k,top+ch),(cx-3.75*k,top+ch)])
    bt=top+ch+2.5; bh=7*k; w=3.75*k; fy=bt+3.5*k; fd=2.25*k
    cuerpo=Polygon([(cx-w,bt),(cx+w,bt),(cx+w,bt+bh),(cx-w,bt+bh)])
    al=Polygon([(cx-w,fy),(cx-w-fd,fy+fd),(cx-w-fd,bt+bh+1.25*k),(cx-w,bt+bh+0.25*k)])
    ar=Polygon([(cx+w,fy),(cx+w+fd,fy+fd),(cx+w+fd,bt+bh+1.25*k),(cx+w,bt+bh+0.25*k)])
    return [cap,unary_union([cuerpo,al,ar])], bt+bh
plat=rect(3,20.5,5,1.5)+rect(16,20.5,5,1.5)
n,_=nave_k(6.3); svg('estado-d1','D · apagado',dd(n)+plat)
n,b=nave_k(3.5); svg('estado-d2','D · despegando',dd(n)+plat,llama(12,b+2.5,3,21.6-(b+2.5)))
n,b=nave_k(1.5); svg('estado-d3','D · activo',dd(n),llama(12,b+2.5,5,22-(b+2.5)))
n,_=nave_k(6.3); inc=[rotate(g,28,origin=(12,17)) for g in n]
svg('estado-d4','D · falló',d(inc[1])+plat,error=d(inc[0]))
