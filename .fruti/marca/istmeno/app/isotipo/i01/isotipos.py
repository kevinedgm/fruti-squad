# Isotipos ronda 1 (tras investigación): una idea reconocible + un giro (doble lectura), formas sólidas, B/N de 1 bit.
import math
from shapely.geometry import Polygon,Point,LineString,box
from shapely.ops import unary_union
from shapely import affinity
def R(g,r): return g.buffer(-r,join_style=1).buffer(r,join_style=1)
def hoja(bx,by,ang,L,W,curva=0):
    pts=[(bx-W/2,by),(bx-W*.42,by-L*.45),(bx-W*.16,by-L*.82),(bx,by-L),(bx+W*.16,by-L*.82),(bx+W*.42,by-L*.45),(bx+W/2,by)]
    return affinity.rotate(Polygon(pts),ang,(bx,by))
def gota(cx=50,cy=62,r=30,top=6):
    d=Point(cx,cy).buffer(r,128); a=math.asin(r/(cy-top)); t=math.pi/2-a
    p=Polygon([(cx,top),(cx-r*math.cos(t)*1.0,cy-r*math.sin(t)),(cx+r*math.cos(t),cy-r*math.sin(t))])
    return R(unary_union([d,p]),1.2)
def P1():   # gota con agave en negativo
    g=gota()
    ag=unary_union([hoja(50,86,0,46,10),hoja(50,86,-28,38,9.5),hoja(50,86,28,38,9.5),hoja(50,86,-56,28,9),hoja(50,86,56,28,9)])
    return g.difference(ag.intersection(g.buffer(-4.5)))
def P2():   # agave de triángulos del bordado = también corona / sol naciente
    cx,cy=50,74; piña=Point(cx,cy).buffer(15,96).intersection(box(0,0,100,cy+15))
    hs=[]
    for i,a in enumerate([-72,-48,-24,0,24,48,72]):
        L=[30,40,50,58,50,40,30][i]; W=[13,14,15,16,15,14,13][i]
        t=Polygon([(cx-W/2,cy-11),(cx+W/2,cy-11),(cx,cy-11-L)]); hs.append(affinity.rotate(t,a,(cx,cy)))
    hojas=unary_union(hs).difference(Point(cx,cy).buffer(18.5,96))
    base=box(18,cy+19,82,cy+24)
    return unary_union([hojas,piña.difference(box(0,cy,100,cy+2.4)),base])
def P3():   # alambique de barro: la olla lleva un agave en negativo; el cuello termina en gota
    olla=Point(42,64).buffer(28,128); montera=R(Polygon([(30,38),(54,38),(49,22),(35,22)]),1.5)
    cuello=LineString([(46,27),(70,20),(82,30),(82,52)]).buffer(4.2,cap_style=2,join_style=1)
    gt=gota(82,66,5.2,55)
    ag=unary_union([hoja(42,84,0,34,8.5),hoja(42,84,-30,28,8),hoja(42,84,30,28,8)])
    cuerpo=unary_union([olla,montera.difference(olla.buffer(2.6))]).difference(Point(42,64).buffer(28,128).difference(olla))
    cuerpo=unary_union([olla.difference(ag.intersection(olla.buffer(-4))),montera.difference(olla.buffer(2.8))])
    return unary_union([cuerpo,cuello.difference(montera.buffer(2.8)).difference(olla.buffer(2.8)),gt])
D={'p1':('1 · Gota de agave','Una gota de mezcal con un agave tallado en su interior: «del agave a la gota», el proceso completo en una forma. Espacio negativo con doble lectura (técnica FedEx).',P1),
   'p2':('2 · Agave del bordado','Un agave cuyas hojas son exactamente los triángulos del calado del logo. Segunda lectura: sol naciente o corona sobre el horizonte.',P2),
   'p3':('3 · Alambique con alma de agave','La olla de barro del palenque con su montera y serpentín, que termina en una gota. Dentro de la olla, un agave en negativo.',P3)}
def svg(g):
    def ring(c): return 'M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in list(c.coords)[:-1])+'Z'
    ps=[g] if g.geom_type=='Polygon' else [p for p in g.geoms if p.geom_type=='Polygon']
    d=''.join(ring(p.exterior)+''.join(ring(i) for i in p.interiors) for p in ps)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="{d}"/></svg>'
def banco(D):
    for k,(t,i,f) in D.items(): open(f'{k}.svg','w').write(svg(f().simplify(.08)))
    cel=lambda k,z,bg,fg,extra='': f'<div class=m style="width:{max(z+20,36)}px;height:{max(z+20,36)}px;background:{bg};color:{fg}"><div style="width:{z}px;height:{z}px;{extra}">{open(k+".svg").read()}</div></div>'
    h=['<!doctype html><meta charset=utf-8><title>App · isotipo · ronda 1</title><style>body{margin:0;padding:28px;background:#fff;font:14px/1.45 system-ui,sans-serif;color:#000}h1{font-size:22px;margin:0}section{display:grid;grid-template-columns:260px auto;gap:18px;margin:26px 0;align-items:center;border-top:1px solid #ddd;padding-top:22px}h2{font-size:16px;margin:0}p{margin:4px 0 0;color:#444}.f{display:flex;gap:10px;align-items:end}.m{display:grid;place-items:center;border:1px solid #e5e5e5}.m svg{width:100%;height:100%;display:block}.lb{font-size:11px;color:#666;text-align:center;margin-top:4px}.c{display:flex;flex-direction:column;align-items:center}</style><h1>Isotipo de la app · ronda 1 · blanco y negro</h1><div>Criterios aplicados: apropiado, distintivo y memorable, simple (Chermayeff &amp; Geismar &amp; Haviv); B/N de 1 bit primero; prueba a 16 px; prueba de ojos entrecerrados (desenfoque); positivo y negativo.</div>']
    for k,(t,i,f) in D.items():
        cs=[(cel(k,220,'#fff','#000'),'220'),(cel(k,64,'#fff','#000'),'64'),(cel(k,32,'#fff','#000'),'32'),(cel(k,16,'#fff','#000'),'16'),(cel(k,220,'#000','#fff'),'negativo'),(cel(k,64,'#fff','#000','filter:blur(2.5px)'),'entrecerrar')]
        h.append(f'<section><div><h2>{t}</h2><p>{i}</p></div><div class=f>'+''.join(f'<div class=c>{c}<div class=lb>{l}</div></div>' for c,l in cs)+'</div></section>')
    open('banco.html','w').write(''.join(h))

if __name__=='__main__': banco(D)
