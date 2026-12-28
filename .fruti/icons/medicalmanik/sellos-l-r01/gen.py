# Sellos · ronda L (2026-12-28): rediseño basado en el logo original. Uso: python3 gen.py → svg/
import os, sys, json
from shapely.geometry import LineString, Polygon, Point, box
from shapely.ops import unary_union
from shapely import affinity
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '../final'))
T = json.load(open(os.path.join(D, '../final/tema.json')))['productos']
ARCH = {'Expediente':'expediente','Agenda':'agenda','Compras':'compras','Farmacia':'farmacia','Impulsa':'impulsa','Grupos':'grupos','Administración':'administracion'}
CUADRO = 'M21 0 H79 A21 21 0 0 1 100 21 V79 A21 21 0 0 1 79 100 H21 A21 21 0 0 1 0 79 V21 A21 21 0 0 1 21 0 Z'
# medidas tomadas de la M original (retícula de 100)
E = 13.6      # grosor de la línea al cruzar el borde (57.04 a 70.67)
Y = 63.85     # altura a la que entra y sale
RX = 3.4      # radio de las esquinas de afuera
RN = 1.7      # radio de los rincones
def banda(*p, e=E, cerrar=False):
    if cerrar: p = list(p) + [p[0], p[1]]
    return LineString(p).buffer(e/2, join_style=2, cap_style=2, mitre_limit=6)
def suaviza(g, rx=RX, rn=RN):
    g = g.buffer(-rx, quad_segs=24).buffer(rx, quad_segs=24)
    return g.buffer(rn, quad_segs=24).buffer(-rn, quad_segs=24)
def ruta(g):
    gs = getattr(g, 'geoms', [g]); d = ''
    for q in gs:
        for r in [q.exterior, *q.interiors]:
            c = list(r.simplify(.015).coords)[:-1]
            d += 'M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in c) + 'Z'
    return d
IN, OUT = (-12, Y), (112, Y)
from dibujos import LINEA
def sello(p, d, tinta=False):
    n = p + ' Manik'; i = ARCH[p]
    if tinta: return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="{n}"><title>{n}</title><mask id="lt-{i}"><path d="{CUADRO}" fill="#fff"/><path d="{d}" fill="#000" fill-rule="evenodd"/></mask><path d="{CUADRO}" fill="currentColor" mask="url(#lt-{i})"/></svg>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="{n}"><title>{n}</title><path d="{CUADRO}" fill="{T[p]["hex"]}"/><path d="{d}" fill="#F6F8FC" fill-rule="evenodd"/></svg>'
CU = box(21,0,79,100).union(box(0,21,100,79)).union(unary_union([Point(x,y).buffer(21, quad_segs=48) for x in (21,79) for y in (21,79)]))
if __name__ == '__main__':
    for p, f in LINEA.items():
        g = f().intersection(CU); d = ruta(g); lados = []
        for x in (0, 99.5):
            q = g.intersection(box(x, 0, x+.5, 100)); lados.append('no toca el borde' if q.is_empty else f'{q.bounds[1]:.1f} a {q.bounds[3]:.1f}')
        print(f'{p:15} entra {lados[0]} · sale {lados[1]} · blanco {g.area/CU.area*100:.0f} %')
        open(f'{D}/svg/{ARCH[p]}.svg','w').write(sello(p, d)); open(f'{D}/svg/{ARCH[p]}-1tinta.svg','w').write(sello(p, d, True))
