import sys,os,math
from shapely.geometry import Polygon,Point,LineString,box
from shapely.ops import unary_union
from shapely.affinity import rotate,translate,scale
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
f=lambda v: ('%.2f'%v).rstrip('0').rstrip('.')
def mano(mirror=False):
    p=unary_union([box(-3,-7,3,0),Point(0,-7).buffer(3,16),LineString([(-3,-2.8),(-5.2,-5.4)]).buffer(1.15,16)])
    dedo=LineString([(0.2,-10),(0.2,-6.8)])
    if mirror: p=scale(p,-1,1,origin=(0,0)); dedo=scale(dedo,-1,1,origin=(0,0))
    return p,dedo
def colocar(g,ang,x,y): return translate(rotate(g,ang,origin=(0,0)),x,y)
def dpoly(g):
    gs=[g] if g.geom_type=='Polygon' else list(g.geoms); s=''
    for p in gs:
        c=list(p.simplify(0.05).exterior.coords)[:-1]; s+='M'+'L'.join(f"{f(x)} {f(y)}" for x,y in c)+'Z'
    return s
def dline(g):
    gs=[g] if g.geom_type=='LineString' else list(g.geoms)
    return ''.join('M'+'L'.join(f"{f(x)} {f(y)}" for x,y in s.simplify(0.05).coords) for s in gs if s.length>0.6)
def svg(id,nombre,cuerpo,css=''):
    st=f".icono-{id}{{stroke-width:var(--icono-trazo,1.5)}}.icono-{id}__impacto{{stroke:var(--icono-acento,currentColor)}}"+css
    open(f"{out}/{id}.svg",'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" class="icono icono-{id}" aria-hidden="true" data-nombre="{nombre}"><style>{st}</style>{cuerpo}</svg>\n')
def anim(id,izq,der,imp):
    # manos: de abiertas (rotadas hacia fuera) a juntas; impacto aparece al chocar. Total 0.5 s, una vez.
    return (f".icono-{id}__izq{{transform-box:view-box;transform-origin:{izq};animation:icono-{id}-izq .28s cubic-bezier(.3,.7,.4,1) both}}"
            f".icono-{id}__der{{transform-box:view-box;transform-origin:{der};animation:icono-{id}-der .28s cubic-bezier(.3,.7,.4,1) both}}"
            f".icono-{id}__impacto{{transform-box:fill-box;transform-origin:center;animation:icono-{id}-impacto .22s ease-out .24s both}}"
            f"@keyframes icono-{id}-izq{{from{{transform:rotate(-14deg)}}to{{transform:none}}}}"
            f"@keyframes icono-{id}-der{{from{{transform:rotate(14deg)}}to{{transform:none}}}}"
            f"@keyframes icono-{id}-impacto{{from{{opacity:0;transform:scale(.4)}}to{{opacity:1;transform:none}}}}"
            f"@media (prefers-reduced-motion:reduce){{.icono-{id}__izq,.icono-{id}__der,.icono-{id}__impacto{{animation:none}}}}")
# A · dos manos a punto de chocar, impacto entre ellas
pi,di=mano(True); pd,dd=mano(False)
L=colocar(pi,15,4.6,21.5); Ld=colocar(di,15,4.6,21.5); R=colocar(pd,-15,19.4,21.5); Rd=colocar(dd,-15,19.4,21.5)
imp='M12 2.5v2.6M8.6 4l1 1.6M15.4 4l-1 1.6'
cA=f'<g class="icono-{{id}}__izq"><path d="{dpoly(L)}"/><path d="{dline(Ld)}"/></g><g class="icono-{{id}}__der"><path d="{dpoly(R)}"/><path d="{dline(Rd)}"/></g><path class="icono-{{id}}__impacto" d="{imp}"/>'
# B · mano delante y mano detrás escalonadas (aplauso visto de lado)
F=colocar(pd,-24,14,22); Fd=colocar(dd,-24,14,22)
Bk=colocar(pd,-38,10.3,20.2)
bk_vis=Bk.exterior.difference(F.buffer(1.6,join_style=2))
bkd=colocar(dd,-38,10.3,20.2).difference(F.buffer(1.6,join_style=2))
impB='M17.5 2.5l-.4 2.4M20.8 4.6l-1.9 1.4M21.4 8.6l-2.3-.2'
cB=f'<g class="icono-{{id}}__izq"><path d="{dline(bk_vis)}"/><path d="{dline(bkd)}"/></g><g class="icono-{{id}}__der"><path d="{dpoly(F)}"/><path d="{dline(Fd)}"/></g><path class="icono-{{id}}__impacto" d="{impB}"/>'
# C · una mano con arcos de impacto (choca contra algo)
H=colocar(pd,-22,10.5,22); Hd=colocar(dd,-22,10.5,22)
impC='M17.2 5.2a6 6 0 0 1 2.6 4.4M19.6 3a9 9 0 0 1 3 6.2'
cC=f'<g class="icono-{{id}}__der"><path d="{dpoly(H)}"/><path d="{dline(Hd)}"/></g><path class="icono-{{id}}__impacto" d="{impC}"/>'
for v,c,iz,de,n in [('a',cA,'4.6px 21.5px','19.4px 21.5px','A · dos manos'),('b',cB,'10.3px 20.2px','14px 22px','B · mano sobre mano'),('c',cC,'10.5px 22px','10.5px 22px','C · una mano')]:
    id=f'aplauso-{v}'
    svg(id,n,c.replace('{id}',id))                                  # estático
    svg(id+'-animado',n+' (animado)',c.replace('{id}',id+'-animado'),anim(id+'-animado',iz,de,None))
