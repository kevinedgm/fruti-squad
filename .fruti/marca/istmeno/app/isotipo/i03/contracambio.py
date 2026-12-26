# Contracambio: variaciones. La onda cruza la figura justo en sus extremos (cero de la onda), para que no queden astillas.
import math,sys
sys.path.insert(0,'../i02')
from abstractos import C,rot,svg
from shapely.geometry import Polygon,box
from shapely.ops import unary_union
def bajo(y,a,per,s=1,cx=50):
    p=[(x/4,y+s*a*math.sin(2*math.pi*(x/4-cx)/per)) for x in range(-40,441)]
    return Polygon(p+[(110,150),(-10,150)])
def rr(x0,y0,x1,y1,r): return box(x0+r,y0+r,x1-r,y1-r).buffer(r,64)
def redonda(g,r): return g.buffer(-r).buffer(r,64)
def a(): # vaso: la base se aligera y se redondea
    return rr(4,-40,96,88,22).intersection(bajo(46,8.5,64)).symmetric_difference(C(50,46,32))
def b(): # disco en disco, ligeramente alto
    return C(50,50,46).intersection(bajo(50,8,60)).symmetric_difference(C(50,50,30))
def c(): # triángulo del calado
    t=Polygon([(50,2),(97,88),(3,88)]); t=t.buffer(-9).buffer(9,64)
    return rr(3,-40,97,92,20).intersection(bajo(56,7,60)).symmetric_difference(redonda(Polygon([(50,2),(88,80),(12,80)]),6))
def centrada(g):   # ajusta al cuadro de 100 con 3 de margen
    from shapely import affinity
    x0,y0,x1,y1=g.bounds; k=94/max(x1-x0,y1-y0); g=affinity.scale(g,k,k,origin=(0,0)); x0,y0,x1,y1=g.bounds
    return affinity.translate(g,50-(x0+x1)/2,50-(y0+y1)/2)
D=[('5a-vasija','5A · Vasija','La idea original, afinada: base más ligera, esquinas redondas y la onda cruzando justo en los extremos del círculo.',a),
   ('5b-jicara','5B · Jícara','El cuadro desaparece. Dos discos y una onda: la base se vuelve un cuenco que sostiene al círculo.',b),
   ('5c-triangulo','5C · Triángulo','El círculo se cambia por el triángulo del calado del logo, con puntas redondas.',c)]
if __name__=='__main__':
    h='''<!doctype html><meta charset=utf-8><title>Contracambio · tres variaciones</title><style>body{margin:0;padding:32px;background:#fff;color:#000;font:14px/1.4 system-ui,sans-serif}h1{font-size:22px;margin:0 0 20px}main{display:grid;grid-template-columns:repeat(3,1fr);gap:32px}svg{display:block;width:100%}.g{padding:20px 30px}.n{background:#000;color:#fff;padding:36px 60px;margin:14px 0}.r{display:flex;gap:18px;align-items:center;margin:14px 0}h2{font-size:17px;margin:0}p{margin:3px 0;color:#444}</style><h1>Contracambio · tres variaciones</h1><main>'''
    for k,n,d,f in D:
        s=svg(centrada(f()).simplify(.02)); open(k+'.svg','w').write(s)
        q=lambda w,x='':f'<div style="width:{w}px;{x}">{s}</div>'
        h+=f'<section><div class=g>{s}</div><div class=n>{s}</div><div class=r>{q(64)}{q(32)}{q(24)}{q(16)}{q(64,"filter:blur(2.5px)")}</div><h2>{n}</h2><p>{d}</p></section>'
    open('banco.html','w').write(h+'</main>')
