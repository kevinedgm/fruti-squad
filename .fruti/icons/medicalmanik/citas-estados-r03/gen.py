# Varios indicadores en una cita · tres formas de combinarlos (Picto, 2026-12-30). Uso: python3 gen.py → svg/ y propuesta.html
import os,json,io,contextlib,importlib.util
D=os.path.dirname(os.path.abspath(__file__));s=importlib.util.spec_from_file_location('b',os.path.join(D,'../citas-estados-r02/gen.py'));b=importlib.util.module_from_spec(s)
with contextlib.redirect_stdout(io.StringIO()): s.loader.exec_module(b)
os.chdir(D);l,c,r,red,U,T,a=b.l,b.c,b.r,b.red,b.U,b.T,b.a
from shapely.geometry import Polygon,box
from shapely import affinity as af
# signos sin fondo, para ir juntos
corazon=U([c(4.75,5.5,3.75),c(11.25,5.5,3.75),Polygon([(1.75,7.75),(8,14.7),(14.25,7.75),(11,3),(8,4.4),(5,3)])]).buffer(-.4).buffer(.4)
campana=U([c(8,6.5,4.5),box(3.5,6.5,12.5,10.5),r(1.7,9.7,12.6,2.3,1.1),r(7.1,.9,1.8,3,.9),c(8,13.2,1.75).intersection(box(5,13,11,16))])
pulgar=U([r(1.2,7,2.9,7.6,.9),r(5,6.4,9.6,8.2,2.2),red([(5,9),(7.4,3.4),(7.7,1.1),(9.4,.9),(10.7,2.4),(10.3,5),(9.6,8)],.55)])
sentada=U([c(6.2,2.9,2.15),l([(6.2,7.2),(6.2,10)],3),l([(6.2,10.2),(11,10.2)],2.6),l([(11.4,10.4),(11.4,13.9)],2.2),l([(2.2,6.3),(2.2,14.2)],1.5),l([(2.2,13.4),(8,13.4)],1.5)])
puerta=U([r(6.8,1.2,8,13.6,1.8).difference(r(8.6,3,4.4,10,.5)),l([(1.4,8),(8.4,8)],1.8).union(l([(5.9,5.2),(8.8,8),(5.9,10.8)],1.8))])
puerta=U([b.borde(r(6.6,1.1,8.2,13.8,2),1.6).difference(box(5.5,5,8.6,11)),l([(1.6,8),(10,8)],1.8),l([(7.3,5.2),(10.1,8),(7.3,10.8)],1.8)])
SIG={'programada':campana,'confirmo':pulgar,'no-confirmo':b.duda(8,7.5,1.5,2.5),'en-sala':sentada,'atendida':l([(2.6,8.6),(6.3,12.2),(13.4,4.2)],2.7),'cancelada':b.X(4.4,2.7),'sin-cita':puerta,'alerta':corazon.difference(b.adm(4.9,8.1,11,1.7))}
P={k:a.d(g) for k,g in SIG.items()}
os.makedirs('svg',exist_ok=True)
for k,g in SIG.items():
    q=g.bounds;assert min(q[0],q[1],16-q[2],16-q[3])>=.3,(k,q)
    open(f'svg/{k}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" fill="currentColor" fill-rule="evenodd" aria-hidden="true"><path d="{P[k]}"/></svg>\n')
open('propuesta.html','w').write(open('plantilla.html').read().replace('/*DATOS*/',f'const P={json.dumps(P)},T={json.dumps(T,ensure_ascii=False)};'))
