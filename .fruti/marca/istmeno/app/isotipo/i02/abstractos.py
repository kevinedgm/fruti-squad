# Isotipos ronda 2: seis lenguajes artísticos abstractos, 1 bit. Lienzo 100x100.
import math
from shapely.geometry import Polygon,Point,LineString,box
from shapely.ops import unary_union
from shapely import affinity
C=lambda x,y,r: Point(x,y).buffer(r,128)
rot=lambda g,a,c=(50,50): affinity.rotate(g,a,c)
def suave(g,r): return g.buffer(r).buffer(-2*r).buffer(r)
def bajo(y,a,fase=0,n=1):   # todo lo que queda bajo una onda
    p=[(x,y+a*math.sin(2*math.pi*n*x/100+fase)) for x in range(-10,111)]
    return Polygon(p+[(110,130),(-10,130)])
def corte():        # disco partido y desplazado: queda un paso angosto y nace una onda
    r=29; d=20
    a=C(50-d,50,r).intersection(box(-50,0,150,50)); b=C(50+d,50,r).intersection(box(-50,50,150,100))
    return unary_union([a,b.union(box(50+d-r,49.9,50-d+r,50.1))])
def vapor():        # líneas que pasan de líquido (grueso) a vapor (fino)
    d=C(50,50,46); y=100; out=[]
    for g,h in [(17,4),(13,4.4),(9.5,4.8),(6.8,5.2),(4.6,5.6),(3,6),(2,6)]:
        out.append(bajo(y-g,5,.6).difference(bajo(y,5,.6))); y-=g+h
    return unary_union(out).intersection(d)
def giro():         # siete hojas curvas en rotación
    h=C(50+17,50-23,30).intersection(C(50-13,50-23,30)); h=C(74,26,34).difference(C(84,36,34)).intersection(C(50,50,46))
    return unary_union([rot(h,360/7*i) for i in range(7)]).difference(C(50,50,7))
def telar():        # módulos: triángulo y cuarto de círculo, rotados como puntadas
    s,g=28.6,3; o=[7.1-3+(s+g)*i for i in range(3)]; out=[]
    def T(x,y,k): return rot(Polygon([(x,y),(x+s,y+s),(x,y+s)]),90*k,(x+s/2,y+s/2))
    def Q(x,y,k): return rot(C(x,y+s,s).intersection(box(x,y,x+s,y+s)),90*k,(x+s/2,y+s/2))
    for f,row in enumerate([['T0','Q1','T1'],['Q0','D0','Q2'],['T3','Q3','T2']]):
        for c,m in enumerate(row):
            x,y,k=o[c],o[f],int(m[1])
            out.append(T(x,y,k) if m[0]=='T' else Q(x,y,k) if m[0]=='Q' else C(x+s/2,y+s/2,s/2))
    return unary_union(out)
def contra():       # figura y fondo se intercambian al cruzar la onda
    return box(5,5,95,95).buffer(0).intersection(bajo(50,11)).symmetric_difference(C(50,50,31))
def papel():        # papel recortado: gesto orgánico, asimétrico
    def e(x,y,a,b,t): return rot(affinity.scale(C(x,y,1),a,b),t,(x,y))
    lob=[e(50,28,8,24,6),e(29,38,7.5,20,-38),e(73,40,7.5,20,42),e(25,64,7,18,-72),e(76,68,7,19,78),e(50,68,9,24,-4)]
    return suave(unary_union(lob),2.6)
D=[('corte','1 · Corte','Un disco partido y desplazado. Dos masas que solo se tocan en un paso angosto.',corte),
   ('vapor','2 · Vapor','Op art. Las bandas adelgazan al subir: de líquido a vapor.',vapor),
   ('giro','3 · Giro','Siete hojas curvas en rotación, como una planta vista desde arriba.',giro),
   ('telar','4 · Telar','Módulos geométricos rotados como puntadas de un bordado.',telar),
   ('contra','5 · Contracambio','Figura y fondo se invierten al cruzar una onda.',contra),
   ('papel','6 · Papel recortado','Gesto orgánico y asimétrico, cortado a tijera.',papel)]
def svg(g):
    ps=[g] if g.geom_type=='Polygon' else [p for p in g.geoms if p.geom_type=='Polygon']
    ring=lambda c:'M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in list(c.coords)[:-1])+'Z'
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="'+''.join(ring(p.exterior)+''.join(map(ring,p.interiors)) for p in ps)+'"/></svg>'
if __name__=='__main__':
    h='''<!doctype html><meta charset=utf-8><title>Isotipo · ronda 2 · abstractos</title><style>body{margin:0;padding:32px;background:#fff;color:#000;font:14px/1.4 system-ui,sans-serif}h1{font-size:22px;margin:0 0 20px}main{display:grid;grid-template-columns:repeat(3,1fr);gap:36px 28px}svg{display:block;width:100%}.g{width:250px;padding:20px}.r{display:flex;gap:14px;align-items:center;margin:8px 0 12px}.n{background:#000;color:#fff;padding:9px}h2{font-size:16px;margin:0}p{margin:2px 0;color:#444}</style><h1>Isotipo · ronda 2 · seis lenguajes abstractos</h1><main>'''
    for k,t,d,f in D:
        s=svg(f().simplify(.03)); open(k+'.svg','w').write(s)
        z=lambda n,x='':f'<div style="width:{n}px;{x}">{s}</div>'
        h+=f'<section><div class=g>{s}</div><div class=r>{z(64)}{z(32)}{z(16)}<div class=n>{z(52)}</div>{z(52,"filter:blur(2.5px)")}</div><h2>{t}</h2><p>{d}</p></section>'
    open('banco.html','w').write(h+'</main>')
