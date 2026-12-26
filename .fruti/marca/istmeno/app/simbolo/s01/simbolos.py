# Símbolo pictórico para la app, ronda 1. Rasgos tomados del logo ISTMEÑO (cualidades, no copia):
# masa gruesa y redondeada, calado de triángulos como vacío, y la ondulación de la tilde de la Ñ.
import math
from shapely.geometry import Polygon,Point,LineString,box
from shapely.ops import unary_union
from shapely import affinity
R=lambda g,r: g.buffer(-r,join_style=1).buffer(r,join_style=1)        # redondea esquinas convexas
def tri(cx,cy,s,up=True):
    h=s*math.sqrt(3)/2; return Polygon([(cx-s/2,cy+h/2),(cx+s/2,cy+h/2),(cx,cy-h/2)] if up else [(cx-s/2,cy-h/2),(cx+s/2,cy-h/2),(cx,cy+h/2)])
def onda(y,a,x0=0,x1=100,n=1.0,w=8):
    pts=[(x,y+a*math.sin((x-x0)/(x1-x0)*2*math.pi*n)) for x in [x0+i*(x1-x0)/80 for i in range(81)]]; return LineString(pts).buffer(w/2,cap_style=1)
def a_pina():   # piña de agave calada
    cuerpo=affinity.scale(Point(50,60).buffer(30,64),1.08,1)
    hojas=unary_union([R(Polygon([(38,40),(50,6),(62,40)]),3),R(affinity.rotate(Polygon([(38,42),(50,10),(62,42)]),-38,(50,44)),3),R(affinity.rotate(Polygon([(38,42),(50,10),(62,42)]),38,(50,44)),3)])
    g=unary_union([cuerpo,hojas]); hue=[]
    for fila,(y,xs) in enumerate([(52,(38,50,62)),(66,(44,56)),(66,(32,68))]):
        for x in xs: hue.append(tri(x,y,11,up=fila!=1))
    hue+= [tri(50,64,11,False)]
    return R(g,2).difference(unary_union([R(t,1.2) for t in hue]))
def b_gota():   # gota de mezcal cortada por la tilde
    g=unary_union([Point(50,64).buffer(28,64),Polygon([(50,6),(26,52),(74,52)])]); g=R(g,4)
    return g.difference(onda(47,5,14,86,1,7))
def c_agave():  # agave radial de triángulos
    hojas=[]
    for i,ang in enumerate([-70,-46,-23,0,23,46,70]):
        L=46 if i in (2,3,4) else 38
        p=Polygon([(43,88),(57,88),(50,88-L-12)]); hojas.append(R(affinity.rotate(p,ang,(50,88)),2.2))
    g=unary_union(hojas); return g.difference(unary_union([LineString([(50,88),(50+60*math.sin(math.radians(a+11.5)),88-60*math.cos(math.radians(a+11.5)))]).buffer(1.6) for a in [-70,-46,-23,0,23,46]]))
def d_jicara(): # jícara con banda bordada y tilde-aroma
    taza=Point(50,52).buffer(38,64).intersection(box(0,52,100,100)); taza=R(unary_union([taza,box(12,48,88,56)]),3)
    banda=unary_union([tri(20+12*i,70,10,i%2==0) for i in range(6)])
    return unary_union([taza.difference(banda),onda(28,6,22,78,1,8)])
D={'a':('A · Piña calada','El corazón del agave, con el calado del logo como vacío.',a_pina),
   'b':('B · Gota y tilde','Una gota de mezcal partida por la ondulación de la Ñ.',b_gota),
   'c':('C · Agave de triángulos','El agave como estallido de triángulos redondeados: el calado vuelto forma.',c_agave),
   'd':('D · Jícara bordada','La jícara para catar, con una banda de triángulos y el aroma como tilde.',d_jicara)}
def svg(g):
    def ring(c): return 'M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in list(c.coords)[:-1])+'Z'
    ps=[g] if g.geom_type=='Polygon' else list(g.geoms)
    d=''.join(ring(p.exterior)+''.join(ring(i) for i in p.interiors) for p in ps)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="{d}"/></svg>'
if __name__=='__main__':
    for k,(t,i,f) in D.items(): open(f'{k}.svg','w').write(svg(f()))
    cel=lambda k,z,bg,fg: f'<div class=m style="width:{z+24}px;height:{z+24}px;background:{bg};color:{fg}"><div style="width:{z}px;height:{z}px">{open(k+".svg").read()}</div></div>'
    h=['<!doctype html><meta charset=utf-8><title>App · símbolo · ronda 1</title><style>body{margin:0;padding:28px;background:#E9E6E0;font:14px/1.45 system-ui,sans-serif;color:#29211D}h1{font-size:22px;margin:0}section{display:grid;grid-template-columns:230px auto;gap:18px;margin:22px 0;align-items:center}h2{font-size:16px;margin:0}p{margin:4px 0 0;color:#5f544c}.f{display:flex;gap:10px;align-items:end}.m{border-radius:18px;display:grid;place-items:center}.m svg{width:100%;height:100%;display:block}</style><h1>Símbolo pictórico de la app · ronda 1</h1><div>Una sola tinta. Rasgos del logo: masa gruesa y redonda, calado de triángulos, ondulación de la tilde. Tamaños 160, 48 y 24 px; oro sobre granate y tinta sobre papel.</div>']
    for k,(t,i,f) in D.items():
        h.append(f'<section><div><h2>{t}</h2><p>{i}</p></div><div class=f>{cel(k,160,"#67041F","#DFA015")}{cel(k,48,"#67041F","#DFA015")}{cel(k,24,"#67041F","#DFA015")}{cel(k,160,"#FAF6F3","#29211D")}{cel(k,48,"#FAF6F3","#29211D")}{cel(k,24,"#FAF6F3","#29211D")}</div></section>')
    open('banco.html','w').write(''.join(h))
