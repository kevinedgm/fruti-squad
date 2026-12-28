import sys
g = sys.modules.get('__main__') if hasattr(sys.modules.get('__main__'), 'banda') else __import__('gen')
from shapely.geometry import Point, Polygon
from shapely import affinity
from shapely.ops import unary_union
b, s, Y, IN, OUT, RX = g.banda, g.suaviza, g.Y, g.IN, g.OUT, g.RX
# La misma línea del logo entra por la izquierda y sale por la derecha; en medio dibuja el producto.
def stubs(x0,x1): return b(IN,(x0,Y))|b((x1,Y),OUT)
def expediente(): return s(stubs(18,82)|b((19,21),(41,21),(49,34),(81,34),(81,82),(19,82),cerrar=True,e=12))
def agenda():     return s(b(IN,(17,Y),(34,84),(42,84),(66,20),(74,20),(87,Y),OUT))
def compras():    return s(stubs(24,76)|b((23,17),(77,17),(77,85),(63.5,73.5),(50,85),(36.5,73.5),(23,85),cerrar=True,e=11.5),2.6,1.4)|s(b((39,41),(61,41),e=10),RX)
def farmacia():
    k=[(38,17),(62,17),(62,41),(84,41),(84,65),(62,65),(62,88),(38,88),(38,65),(16,65),(16,41),(38,41)]
    return s(b(IN,(16,Y))|b((84,Y),OUT)|b(*k,cerrar=True,e=11.5))
def impulsa():    return s(b(IN,(14,Y),(32,40),(38,40),(48,66),(54,66),(80,24))|b((56,20.8),(81,20.8),(81,48)))
def grupos():     return s(b(IN,(10,Y),(17,45),(41,45),(50,72),(59,52),(80,52),(86,Y),OUT))|Point(29,23).buffer(10.5,quad_segs=48)|Point(69.5,32).buffer(9,quad_segs=48)
def admin():
    cy=Y-8; o=Point(50,cy).buffer(24,quad_segs=48)
    for i in range(8): o=o.union(affinity.rotate(Polygon([(43.5,cy-21),(45.4,cy-30.5),(54.6,cy-30.5),(56.5,cy-21)]),i*45,origin=(50,cy)))
    return s(o|b(IN,OUT),2,1.7).difference(Point(50,cy).buffer(10.5,quad_segs=48))
LINEA = {'Expediente':expediente,'Agenda':agenda,'Compras':compras,'Farmacia':farmacia,'Impulsa':impulsa,'Grupos':grupos,'Administración':admin}
