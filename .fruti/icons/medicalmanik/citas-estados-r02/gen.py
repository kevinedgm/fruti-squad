# Estados de las citas · tres estilos (Picto, 2026-12-30). Uso: python3 gen.py → svg/ y propuesta.html. Significados y colores de ../citas-estados-r01
import os,json,math,importlib.util
D=os.path.dirname(os.path.abspath(__file__));s=importlib.util.spec_from_file_location('a','../citas-estados-r01/gen.py' if 0 else os.path.join(D,'../citas-estados-r01/gen.py'));a=importlib.util.module_from_spec(s)
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): s.loader.exec_module(a)
os.chdir(D);l,c,r,red,U,T,espejo=a.l,a.c,a.r,a.red,a.U,a.T,a.espejo
from shapely.geometry import Polygon,box
from shapely import affinity as af
arc=lambda x,y,R,i,f,n=40:[(x+R*math.cos(math.radians(i+(f-i)*t/n)),y+R*math.sin(math.radians(i+(f-i)*t/n))) for t in range(n+1)]
ar=lambda R=6.2,w=1.6:c(8,8,R+w/2).difference(c(8,8,R-w/2))
borde=lambda g,w=1.5:g.buffer(-w*0).difference(g.buffer(-w))
chk=lambda x,y,s=1,w=1.6:l([(x-3.1*s,y+.2*s),(x-.9*s,y+2.4*s),(x+3.2*s,y-2.2*s)],w)
duda=lambda x,y,s=1,w=1.5:U([l([(x+2*s*math.cos(t),y-1.9*s+2*s*math.sin(t)) for t in [math.radians(180+i*225/14) for i in range(15)]]+[(x,y+.9*s)],w),c(x,y+3.1*s,w*.6)])
adm=lambda y1,y2,y3,w,e=1.05:U([l([(8,y1),(8,y2)],w),c(8,y3,w/2*e+.1)])
manos=lambda k=1,w=1.5:l([(8,8-3.2*k),(8,8.2),(8+2.2*k,8+1.5*k)],w)
tri=red([(8,.2),(16.2,14.8),(-.2,14.8)],1.5)
X=lambda k,w:U([l([(8-k,8-k),(8+k,8+k)],w),l([(8+k,8-k),(8-k,8+k)],w)])
sillon=lambda w:U([l([(1.8,7.3),(1.8,12.2),(14.2,12.2),(14.2,7.3)],w),l([(4.8,9.2),(4.8,4.4)]+arc(6.8,4.4,2,180,270,8)+arc(9.2,4.4,2,270,360,8)+[(11.2,9.2),(4.8,9.2)],w),l([(3.7,12.4),(3.7,14.2)],w),l([(12.3,12.4),(12.3,14.2)],w)])
G=a.globo
linea={'programada':U([ar(6.25,1.5),manos()]),'confirmo':U([borde(G),chk(8,6.7,.85,1.5)]),'no-confirmo':U([borde(espejo(G)),duda(8,6.1,.78,1.4)]),
'en-sala':sillon(1.5),'atendida':U([l(arc(8,8,6.25,10,295),1.5),chk(9.4,6.9,1.35,1.6)]),'cancelada':U([borde(r(1,1,14,14,3.4)),X(2.3,1.5)]),
'sin-cita':borde(a.rayo.buffer(.45),1.35),'alerta':U([borde(tri.buffer(.2)),adm(6,8.9,11.4,1.5)])}
# ficha: mismo círculo suave; el signo va solo, más grande
base=c(8,8,7.7)
mini=af.scale(a.F['en-sala'],.62,.62,origin=(8,8))
ficha={'programada':manos(1.25,1.8),'confirmo':chk(8,7.9,1.05,1.9),'no-confirmo':duda(8,7.7,1.05,1.8),'en-sala':mini,'atendida':U([chk(6.3,8,.95,1.6),l([(8.5,10.3),(12.7,5.9)],1.6)]),'cancelada':X(2.6,1.9),'sin-cita':af.scale(a.rayo,.7,.7,origin=(8,8)),'alerta':adm(4.4,8.6,11.6,2)}
# avance: el círculo se llena
R=ar(6.2,1.6);cuna=lambda i,f,q=4.1:Polygon([(8,8)]+arc(8,8,q,i,f))
avance={'programada':U([l(arc(8,8,6.2,i*60-90-17,i*60-90+17,8),1.7) for i in range(6)]),'confirmo':U([R,cuna(-90,90)]),'no-confirmo':U([R,c(8,8,1.7)]),'en-sala':U([R,cuna(-90,180)]),
'atendida':a.F['atendida'],'cancelada':U([R,l([(3.7,12.3),(12.3,3.7)],1.6)]),'sin-cita':red([(8,.2),(15.8,8),(8,15.8),(.2,8)],1.2),'alerta':a.F['alerta']}
E3={'linea':('Línea','Contorno fino con los mismos símbolos conocidos.',linea),'ficha':('Ficha','Todos comparten un círculo suave y adentro va solo el signo.',ficha),'avance':('Avance','El círculo se llena conforme avanza la cita. Los avisos usan otra forma.',avance)}
P={}
for e,(n,f,g) in E3.items():
    os.makedirs('svg/'+e,exist_ok=True);P[e]={}
    for k in T:
        b=g[k].bounds;assert min(b[0],b[1],16-b[2],16-b[3])>=.05,(e,k,b)
        P[e][k]=([[a.d(base),.14]] if e=='ficha' else [])+[[a.d(g[k]),1]]
        open(f'svg/{e}/{k}.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" fill="currentColor" fill-rule="evenodd" aria-hidden="true">'+''.join(f'<path d="{d}"'+(f' fill-opacity="{o}"' if o<1 else '')+'/>' for d,o in P[e][k])+'</svg>\n')
mez=lambda h,o=.14:'#'+''.join(f'{round(int(h[i:i+2],16)*o+255*(1-o)):02X}' for i in(1,3,5))
print('ficha, signo sobre círculo:',{k:a.C(v[2],mez(v[2])) for k,v in T.items()})
open('propuesta.html','w').write(open('plantilla.html').read().replace('/*DATOS*/',f'const E={json.dumps({k:v[:2] for k,v in E3.items()},ensure_ascii=False)},P={json.dumps(P)},T={json.dumps(T,ensure_ascii=False)};'))
