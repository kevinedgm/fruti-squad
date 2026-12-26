# Dibujos de estado de la app (Mango, variante spot) en el lenguaje de la Jícara: sol, ola y cuenco. Dos tonos, sin contorno.
# Regla: el cobre aparece solo cuando hay trabajo hecho.
import sys,os,math; sys.dont_write_bytecode=True
A=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A+'/../../logo/l01']
from logo import simbolo,camino
from shapely.geometry import Point,Polygon,LineString
def _svg(c,n): return f'<svg class="dibujo" viewBox="0 0 120 84" data-dibujo="{n}" aria-hidden="true">{c}</svg>'
def dia_cumplido():
    """El sol se mete en el agua y deja su reflejo: el día terminó."""
    y=lambda x,c,a: c-a*math.sin(2*math.pi*(x-60)/44); X=[k*.5 for k in range(241)]
    sol=Point(60,38).buffer(32,64).intersection(Polygon([(x,y(x,45,3.5)) for x in X]+[(120,-20),(0,-20)]))
    banda=lambda c,w: LineString([(x,y(x,c,3.5)) for x in X if 60-w<=x<=60+w]).buffer(3,16)
    return _svg(f'<path fill="var(--ist-a-marca)" d="{camino(sol.simplify(.04))}"/>'+''.join(f'<path fill="var(--ist-s-marca)" d="{camino(banda(c,w).simplify(.04))}"/>' for c,w in ((53.5,38),(65,25),(76.5,11))),'dia-cumplido')
def cuenco_vacio():
    """La Jícara sin su sol: el lugar está listo y falta empezar."""
    g=simbolo(80,0,2); b=g.bounds; from shapely import affinity
    g=affinity.translate(g,60-(b[0]+b[2])/2,0); sol,cuenco=sorted(g.geoms,key=lambda p:p.bounds[1])
    return _svg(f'<path fill="var(--ist-s-marca)" d="{camino(cuenco.simplify(.04))}"/><path fill="none" stroke="var(--ist-t-borde-control)" stroke-width="2.5" stroke-linecap="round" stroke-dasharray=".1 6" d="{camino(sol.buffer(-1.5).simplify(.04))}"/>','cuenco-vacio')
