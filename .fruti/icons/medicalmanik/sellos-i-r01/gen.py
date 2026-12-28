# Sellos · interior r01 (2026-12-28): contenedores vigentes de ../final/svg sin cambio; se sustituye solo la M de adentro.
# Uso: python3 gen.py → svg/<opcion>-<producto>[-1tinta].svg
import os, sys, importlib.util
D = os.path.dirname(os.path.abspath(__file__)); L = os.path.join(D, '../sellos-l-r01')
sys.path[:0] = [L, os.path.join(D, '../final')]
import gen as G  # construcción medida en el logo: grosor, altura y radios
from m_original import M_ORIGINAL
from shapely.geometry import Point, box
from shapely import affinity
b, s, Y, IN, OUT = G.banda, G.suaviza, G.Y, (-20, G.Y), (120, G.Y)
ORDEN = ['expediente','agenda','compras','farmacia','impulsa','grupos','administracion']
# 1 · un solo latido, igual en todos
def latido(): return s(b(IN,(26,Y),(43,24),(51,24),(66,86),(73,86),(80,Y),OUT))
# 2 · cada producto su dibujo
def renglones(): return s(b((20,44),(58,44),e=12.5)|b((20,68),(80,68),e=12.5), 3.4)
def palomita():  return s(b((21,53),(42,74),(81,33)), 3.4)
def cuenta():    return s(b((20,34),(80,34),e=11)|b((20,59),(44,59),e=11)|b((66,59),(80,59),e=11), 3.4)
def capsula():
    o = b((30,52),(70,52),e=1).buffer(15.5,quad_segs=48)
    return affinity.rotate(o.difference(box(47.6,0,52.4,100)), -45, origin=(50,52)).buffer(0)
def subida():    return s(b((15,74),(36,48),(51,65),(80,31)))
def personas():
    def p(x, y, k): return Point(x,y).buffer(10.5*k,quad_segs=48).union(s(affinity.scale(Point(x,y+35*k).buffer(19*k,quad_segs=48),1,1.05).intersection(box(0,0,100,y+34*k)),3))
    return p(35,31,1.18).union(p(74,42,.92).difference(p(35,31,1.18).buffer(4.5)))
def ajustes():   return s(b((18,38),(82,38),e=9)|b((18,67),(82,67),e=9)|Point(62,38).buffer(13,quad_segs=48)|Point(37,67).buffer(13,quad_segs=48),3,1).difference(Point(62,38).buffer(5)|Point(37,67).buffer(5))
PROPIO = dict(zip(ORDEN, [renglones,palomita,cuenta,capsula,subida,personas,ajustes]))
OPC = {'latido': lambda k: latido(), 'propio': lambda k: PROPIO[k]()}
if __name__ == '__main__':
    for o, f in OPC.items():
        for k in ORDEN:
            d = G.ruta(f(k))
            for suf in ('', '-1tinta'):
                t = open(f'{D}/../final/svg/{k}{suf}.svg').read(); assert t.count(M_ORIGINAL) == 1, (k, suf)
                t = t.replace(f'd="{M_ORIGINAL}"', f'fill-rule="evenodd" d="{d}"')
                open(f'{D}/svg/{o}-{k}{suf}.svg', 'w').write(t)
