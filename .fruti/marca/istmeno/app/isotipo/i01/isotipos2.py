import math
from shapely.geometry import Polygon,Point,LineString,box
from shapely.ops import unary_union
from shapely import affinity
from isotipos import R,gota,svg
def hoja(bx,by,ang,L,W):
    # hoja ancha de agave: bordes casi rectos, punta afilada, base ancha
    pts=[(bx-W/2,by),(bx-W*.40,by-L*.55),(bx-W*.12,by-L*.9),(bx,by-L),(bx+W*.12,by-L*.9),(bx+W*.40,by-L*.55),(bx+W/2,by)]
    return affinity.rotate(Polygon(pts),ang,(bx,by))
def agave(cx,by,L,sep):
    spec=[(0,1,.30),(-32,.84,.33),(32,.84,.33),(-64,.62,.37),(64,.62,.37)]
    orden=[3,4,1,2,0]   # de atrás (exteriores) hacia delante (centro)
    hs=[hoja(cx,by,spec[i][0],L*spec[i][1],L*spec[i][1]*spec[i][2]) for i in range(5)]
    out=[]
    for k,i in enumerate(orden):
        delante=unary_union([hs[j] for j in orden[k+1:]]) if k<4 else None
        out.append(hs[i] if delante is None else hs[i].difference(delante.buffer(sep)))
    return unary_union(out)
def P1():
    g=gota(50,62,31,5)
    ag=agave(50,84,44,2.6).union(box(20,82,80,90))
    return g.difference(ag.intersection(g.buffer(-4.5)))
def P2():   # etiqueta de lote con agave en negativo
    tag=R(Polygon([(18,30),(50,8),(82,30),(82,92),(18,92)]),7)
    ojo=Point(50,27).buffer(5.5,64)
    ag=agave(50,82,40,2.6).union(box(26,80,74,86))
    return tag.difference(ojo).difference(ag.intersection(tag.buffer(-5)))
def P3():   # sol del Istmo: disco solar con el agave a contraluz y el horizonte de los dos mares
    disco=Point(50,50).buffer(42,128)
    ag=agave(50,80,40,2.6)
    mar=unary_union([box(0,80,100,84),box(0,87.5,100,90.5)])
    return disco.difference(ag.intersection(disco.buffer(-4.5))).difference(mar)
D={'p1':('1 · Gota de agave','Una gota de mezcal con un agave tallado dentro: del campo a la copa en una forma. Espacio negativo con doble lectura.',P1),
   'p2':('2 · Lote de agave','Una etiqueta de lote con un agave en negativo: dice «trazabilidad» y «mezcal» a la vez, que es justo lo que hace la app.',P2),
   'p3':('3 · Sol del Istmo','Un disco solar con el agave a contraluz sobre el horizonte del mar: el origen, el Istmo, en una sola forma circular.',P3)}
if __name__=='__main__':
    from isotipos import banco; banco(D)
