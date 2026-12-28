# Sellos · interior r02, pulido (2026-12-28): contenedores de ../sellos-a-m-archivo/svg sin cambio; se sustituye solo la M de adentro.
# Uso: python3 gen.py → svg/<producto>[-1tinta].svg e interiores.json (lo consume ../final/gen.py)
import os, sys, importlib.util
D = os.path.dirname(os.path.abspath(__file__)); L = os.path.join(D, '../sellos-l-r01')
sys.path[:0] = [L, os.path.join(D, '../final')]
import gen as G  # construcción medida en el logo: grosor, altura y radios
from m_original import M_ORIGINAL
from shapely.geometry import Point, box
from shapely import affinity
b, s, Y, IN, OUT = G.banda, G.suaviza, G.Y, (-20, G.Y), (120, G.Y)
ORDEN = ['expediente','agenda','compras','farmacia','impulsa','grupos','administracion']
# Reglas del pulido: trazo de 12 (controles 10) · separación mínima 6 · esquinas 3.4 · centro óptico en (50, 52), el ticket en 47 por el corte
T, SEP = 12, 6
def barra(x0, x1, y, e=T): return s(b((x0,y),(x1,y),e=e), 3.4)
def renglones(): return barra(21,59,41)|barra(21,79,63)                       # título corto y texto
def palomita():  return s(b((23,52),(42,70),(76,35),e=13.6), 3.4)
def cuenta():    return barra(19,53,35)|barra(64,81,35)|barra(19,53,58)|barra(64,81,58)  # dos conceptos con su importe
def capsula():
    o = b((33,53),(65,53),e=1).buffer(15,quad_segs=48)
    return affinity.rotate(o.difference(box(49-SEP/2,0,49+SEP/2,100)), -45, origin=(49,53)).buffer(0)
def subida():    return s(b((20,73),(37,52),(50,63),(80,33),e=13), 3.4)         # último tramo a 45°, paralelo a la flecha
def personas():
    BASE = 74
    def p(x, y, r, w): return Point(x,y).buffer(r,quad_segs=48), s(affinity.scale(Point(x,BASE).buffer(w,quad_segs=48),1,(BASE-y-r-4)/w).intersection(box(0,0,100,BASE)),3)
    c1, t1 = p(37,33,11.5,21); c2, t2 = p(72,43,9,16); a = c1|t1
    return a|s((c2|t2).difference(a.buffer(SEP)), 3, .5)
def ajustes():
    e, r, h = 10, 13, 5.5
    return s(b((18,38),(82,38),e=e)|b((18,67),(82,67),e=e)|Point(62,38).buffer(r,quad_segs=48)|Point(38,67).buffer(r,quad_segs=48),3,1).difference(Point(62,38).buffer(h,quad_segs=32)|Point(38,67).buffer(h,quad_segs=32))
PROPIO = dict(zip(ORDEN, [renglones,palomita,cuenta,capsula,subida,personas,ajustes]))
if __name__ == '__main__':
    import json
    P = {}
    for k in ORDEN:
        g = PROPIO[k](); x0,y0,x1,y1 = g.bounds; P[k] = G.ruta(g)
        print(f'{k:15} centro {(x0+x1)/2:.1f}, {(y0+y1)/2:.1f} · caja {x1-x0:.0f} × {y1-y0:.0f} · área {g.area:.0f} · {len(P[k])} bytes')
        for suf in ('', '-1tinta'):
            t = open(f'{D}/../sellos-a-m-archivo/svg/{k}{suf}.svg').read(); assert t.count(M_ORIGINAL) == 1, (k, suf)
            open(f'{D}/svg/{k}{suf}.svg', 'w').write(t.replace(f'd="{M_ORIGINAL}"', f'fill-rule="evenodd" d="{P[k]}"'))
    json.dump(P, open(f'{D}/interiores.json', 'w'), indent=1)
