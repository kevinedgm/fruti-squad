# Indicadores de estado de la cita (Picto, 2026-12-30). Uso: pip install shapely; python3 gen.py → svg/ y propuesta.html
# Retícula de 16. Un solo trazado relleno en currentColor, con el signo calado: hereda color y no usa máscaras ni ids.
import os,json,math
from shapely.geometry import LineString,Point,Polygon,box
from shapely.ops import unary_union as U
os.chdir(os.path.dirname(os.path.abspath(__file__)))
Q=8
l=lambda p,w:LineString(p).buffer(w/2,quad_segs=Q)
c=lambda x,y,r:Point(x,y).buffer(r,quad_segs=16)
r=lambda x,y,a,b,q:box(x+q,y+q,x+a-q,y+b-q).buffer(q,quad_segs=Q)
red=lambda p,q:Polygon(p).buffer(-q).buffer(q,quad_segs=Q)
palomita=lambda x,y,s=1,w=1.8:l([(x-3.1*s,y+.2*s),(x-.9*s,y+2.4*s),(x+3.2*s,y-2.2*s)],w)
globo=U([r(1,1.2,14,11,3.2),red([(3.2,9),(3.2,15.4),(8.6,11)],.35)])
espejo=lambda g:__import__('shapely.affinity',fromlist=['x']).scale(g,-1,1,origin=(8,8))
arco=[(8+2*math.cos(a),4.9+2*math.sin(a)) for a in [math.radians(180+i*225/14) for i in range(15)]]
duda=U([l(arco+[(8,7.5)],1.6),c(8,9.85,.98)])
rayo=Polygon([(9.6,1),(2.9,9),(7.2,9),(6.2,15),(13.1,6.7),(8.7,6.7)]).buffer(.45,quad_segs=Q)
F={'programada':U([c(8,8,7).difference(c(8,8,5.2)),l([(8,4.7),(8,8.2),(10.2,9.5)],1.6)]),
'confirmo':globo.difference(palomita(7.95,6.6)),
'no-confirmo':espejo(globo).difference(duda),
'en-sala':U([r(3.2,1.3,9.6,6.4,2.4).difference(U([r(1,5.6,3,7.4,1.5),r(12,5.6,3,7.4,1.5)]).buffer(.9)),r(1,5.6,3,7.4,1.5),r(12,5.6,3,7.4,1.5),r(3,8.7,10,4.3,.4),r(2.4,12,1.9,2.8,.7),r(11.7,12,1.9,2.8,.7)]),
'atendida':c(8,8,7).difference(palomita(7.95,8)),
'cancelada':r(1.3,1.3,13.4,13.4,3).difference(U([l([(5.3,5.3),(10.7,10.7)],1.9),l([(10.7,5.3),(5.3,10.7)],1.9)])),
'sin-cita':rayo,
'alerta':red([(8,.2),(16.2,14.8),(-.2,14.8)],1.5).difference(U([l([(8,5.7),(8,9)],1.8),c(8,11.8,1.05)]))}
# clave: nombre, frase, color, fondo suave
T={'programada':('Programada','Agendada; sin respuesta al recordatorio','#234899','#EDF1FA'),
'confirmo':('Confirmó','Confirmó que viene','#157C4A','#E9F4EE'),
'no-confirmo':('No confirmó','Respondió que no o no está segura','#A05C03','#FBF1E3'),
'en-sala':('En sala','Ya llegó; espera en sala','#00707F','#E2F3F5'),
'atendida':('Atendida','Consulta terminada','#4A5674','#EFF1F6'),
'cancelada':('Cancelada','Se canceló la cita','#BA3D4D','#F9ECED'),
'sin-cita':('Sin cita','Llegó sin cita o es exprés','#6D3BB8','#F2ECFA'),
'alerta':('Alerta','Signos vitales fuera de rango','#B3192B','#FBE4E6')}
n=lambda v:f'{v:.2f}'.rstrip('0').rstrip('.')
def d(g):
    o='';g=g.simplify(.012)
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        for a in [p.exterior,*p.interiors]: o+='M'+'L'.join(f'{n(x)} {n(y)}' for x,y in list(a.coords)[:-1])+'Z'
    return o
os.makedirs('svg',exist_ok=True);I={}
for k,g in F.items():
    a,b,e,f=g.bounds;assert min(a,b,16-e,16-f)>=.3,(k,g.bounds)
    I[k]=d(g);open(f'svg/{k}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" fill="currentColor" fill-rule="evenodd" aria-hidden="true"><path d="{I[k]}"/></svg>\n')
    print(k,[round(v,2) for v in g.bounds],'área',round(g.area,1),'puntos',I[k].count('L'))
f=lambda v:v/12.92 if v<=.04045 else((v+.055)/1.055)**2.4;L=lambda h:sum(w*f(int(h[i:i+2],16)/255) for w,i in zip((.2126,.7152,.0722),(1,3,5)));C=lambda a,b:round((max(L(a),L(b))+.05)/(min(L(a),L(b))+.05),2)
for k,v in T.items(): x=(C(v[2],'#FFFFFF'),C(v[2],v[3]));assert min(x)>=4.5,(k,x);print(k,*x)
json.dump({k:dict(nombre=v[0],descripcion=v[1],color=v[2],suave=v[3]) for k,v in T.items()},open('estados.json','w'),ensure_ascii=False,indent=1)
if os.path.exists('plantilla.html'): open('propuesta.html','w').write(open('plantilla.html').read().replace('/*DATOS*/',f'const P={json.dumps(I)},T={json.dumps(T,ensure_ascii=False)};'))
