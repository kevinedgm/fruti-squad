import sys,math; sys.path.insert(0,'../s01')
from simbolos import R,onda,svg
from shapely.geometry import Polygon,box
from shapely.ops import unary_union
def ene(var):
    x0,x1,y0,y1=22,78,30,94; N=R(box(x0,y0,x1,y1),11)
    m,s=9,11   # margen del vacío al borde, grosor del trazo diagonal
    v1=Polygon([(x0+m,y0+m+s*1.6),(x0+m,y1-m),(x1-m-s*1.25,y1-m)])
    v2=Polygon([(x0+m+s*1.25,y0+m),(x1-m,y0+m),(x1-m,y1-m-s*1.6)])
    g=N.difference(unary_union([R(v1,2),R(v2,2)]))
    if var=='flota': t=onda(15,4.5,28,72,1,9); return unary_union([g,t])
    if var=='corte':  # la tilde se recorta del bloque: el bloque sube y la onda es un vacío
        N2=R(box(x0,12,x1,y1),11); g=N2.difference(unary_union([R(v1,2),R(v2,2)])); return g.difference(onda(23,4,8,92,1,6))
    if var=='borde':  # el borde superior del bloque es la onda
        top=[(x,y0-4+5*math.sin((x-x0)/(x1-x0)*2*math.pi)) for x in [x0+i*(x1-x0)/60 for i in range(61)]]
        B=R(Polygon(top+[(x1,y1),(x0,y1)]),8); return B.difference(unary_union([R(v1,2),R(v2,2)]))
for v in ('flota','corte','borde'): open(f'ene-{v}.svg','w').write(svg(ene(v)))
cel=lambda f,z,bg,fg: f'<div style="width:{z+24}px;height:{z+24}px;background:{bg};color:{fg};border-radius:18px;display:grid;place-items:center"><div style="width:{z}px;height:{z}px">{open(f).read()}</div></div>'
h='<!doctype html><meta charset=utf-8><style>body{margin:0;padding:24px;background:#E9E6E0;font:14px system-ui}.f{display:flex;gap:10px;align-items:end;margin:10px 0}svg{width:100%;height:100%;display:block}</style>'
for v in ('flota','corte','borde'):
    f=f'ene-{v}.svg'; h+=f'<b>{v}</b><div class=f>{cel(f,160,"#67041F","#DFA015")}{cel(f,48,"#67041F","#DFA015")}{cel(f,24,"#67041F","#DFA015")}{cel(f,160,"#FAF6F3","#29211D")}{cel(f,48,"#FAF6F3","#29211D")}{cel(f,24,"#FAF6F3","#29211D")}</div>'
open('ene.html','w').write(h)
