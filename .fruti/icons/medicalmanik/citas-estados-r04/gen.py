# Estados de las citas, literales · r04 (Picto, 2026-12-30). Uso: python3 gen.py → svg/ y propuesta.html. Retícula de 24, relleno sólido.
import os,json,io,contextlib,importlib.util,math
D=os.path.dirname(os.path.abspath(__file__));s=importlib.util.spec_from_file_location('b',os.path.join(D,'../citas-estados-r02/gen.py'));b=importlib.util.module_from_spec(s)
with contextlib.redirect_stdout(io.StringIO()): s.loader.exec_module(b)
os.chdir(D);l,c,r,red,U,T,a=b.l,b.c,b.r,b.red,b.U,b.T,b.a
from shapely.geometry import Polygon,box
HU=1.5   # hueco entre piezas
cal=lambda sig:U([U([r(2,3.6,20,18.8,3.8),]).difference(U([box(0,8.6,24,10.1),l([(7.4,0),(7.4,5)],2.4+2*HU),l([(16.6,0),(16.6,5)],2.4+2*HU),sig])),l([(7.4,2.6),(7.4,5)],2.4),l([(16.6,2.6),(16.6,5)],2.4)])
persona=lambda x=8.4:U([c(x,6.6,4.3),r(x-7.2,12.6,14.4,16,6.6).intersection(box(0,0,24,21.8)).buffer(-1.2).buffer(1.2)])
signo=lambda g:persona().difference(g.buffer(HU)).union(g)
chk=l([(14.6,9.6),(17.2,12.2),(22.2,6.2)],2.6)
dud=U([l([(19+2.7*math.cos(t),6+2.7*math.sin(t)) for t in [math.radians(180+i*225/14) for i in range(15)]]+[(19,10)],2.3),c(19,13.6,1.45)])
adm=U([l([(21.2,5.2),(21.2,12)],2.6),c(21.2,16.4,1.5)])
cor=U([c(6,8.4,4.9),c(13.4,8.4,4.9),Polygon([(2.1,11.4),(9.7,20.9),(17.3,11.4),(13,5),(9.7,6.6),(6.4,5)])]).buffer(-.5).buffer(.5)
pul=l([(-1,11.6),(5.6,11.6),(7.8,7.6),(11,15),(12.8,11.6),(20,11.6)],1.6)
G={'programada':cal(U([r(x,y,2.9,2.9,.8) for y in(12.4,16.8) for x in(5.4,10.55,15.7)])),
'confirmo':signo(chk),'no-confirmo':signo(dud),
'en-sala':U([c(9.4,4.5,3.1),l([(9.4,10.6),(9.4,14.6)],4.4),l([(9.4,15),(16.2,15)],3.8),l([(16.9,15.2),(16.9,20.6)],3.2),l([(3.4,9),(3.4,21.2)],2.2),l([(3.4,19.8),(12.6,19.8)],2.2)]),
'atendida':U([r(3.4,3.4,17.2,19.4,3.4).difference(U([r(7.6,1.2,8.8,5,1.8).buffer(HU),l([(7.8,14.4),(10.8,17.4),(16.4,10.8)],2.4)])),r(7.6,1.2,8.8,5,1.8)]),
'cancelada':cal(U([l([(9.2,13),(14.8,18.6)],2.4),l([(14.8,13),(9.2,18.6)],2.4)])),
'sin-cita':U([c(13.6,3.6,2.7),l([(12.6,9.2),(11.2,14.4)],4.2),l([(11.6,14.4),(14.8,17.2),(15.6,21.6)],2.7),l([(10.8,14.6),(9.6,18.2),(6.2,21.4)],2.7),l([(13.4,8.6),(15.8,12),(19.2,13)],2.2),l([(11.8,8.4),(7.8,10.4),(6.9,13.8)],2.2)]),
'alerta':U([cor.difference(U([pul,adm.buffer(HU)])),adm])}
P={k:a.d(g) for k,g in G.items()}
os.makedirs('svg',exist_ok=True)
for k,g in G.items():
    q=g.bounds;assert min(q[0],q[1],24-q[2],24-q[3])>=.4,(k,q);print(k,[round(v,1) for v in q],'área',round(g.area))
    open(f'svg/{k}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" fill-rule="evenodd" aria-hidden="true"><path d="{P[k]}"/></svg>\n')
json.dump({k:dict(nombre=v[0],descripcion=v[1],color=v[2],suave=v[3]) for k,v in T.items()},open('estados.json','w'),ensure_ascii=False,indent=1)
if os.path.exists('plantilla.html'): open('propuesta.html','w').write(open('plantilla.html').read().replace('/*DATOS*/',f'const P={json.dumps(P)},T={json.dumps(T,ensure_ascii=False)};'))
