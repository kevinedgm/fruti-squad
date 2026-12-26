# Ronda 3 (desde cero): emblemas labrados con varios elementos que cuentan el oficio del mezcal.
# Método prestado de Picto: construcción geométrica, huecos por separación (no rellenos de fondo), verificación en tamaños.
# Cualidades del logo ISTMEÑO: masa gruesa redondeada, calado de triángulos, ondulación de la tilde.
import math
from shapely.geometry import Polygon,Point,LineString,box,MultiPolygon
from shapely.ops import unary_union
from shapely import affinity
def R(g,r): return g.buffer(-r,join_style=1).buffer(r,join_style=1)
def tri(cx,cy,s,ang=0):
    p=Polygon([(cx,cy-s*.58),(cx+s/2,cy+s*.29),(cx-s/2,cy+s*.29)]); return affinity.rotate(p,ang,(cx,cy))
def onda(y,a,x0,x1,n,w,fase=0):
    return LineString([(x,y+a*math.sin(fase+(x-x0)/(x1-x0)*2*math.pi*n)) for x in [x0+i*(x1-x0)/120 for i in range(121)]]).buffer(w/2,cap_style=1)
def hoja(base,ang,L,W):
    bx,by=base; p=Polygon([(bx-W/2,by),(bx-W*.18,by-L*.7),(bx,by-L),(bx+W*.18,by-L*.7),(bx+W/2,by)])
    return affinity.rotate(R(p,1.2),ang,(bx,by))
def agave(cx,by,esc=1,n=7):
    angs=[-64,-42,-20,0,20,42,64][:n]; Ls=[44,56,66,72,66,56,44]
    hs=[hoja((cx,by),a,L*esc,14*esc) for a,L in zip(angs,Ls)]
    nerv=unary_union([LineString([(cx,by-6*esc),(cx+L*esc*.8*math.sin(math.radians(a)),by-L*esc*.8*math.cos(math.radians(a)))]).buffer(.9*esc) for a,L in zip(angs,Ls)])
    return unary_union(hs).difference(nerv)
def sol(cx,cy,r,nr=14,largo=12):
    d=Point(cx,cy).buffer(r,64)
    rayos=unary_union([affinity.rotate(Polygon([(cx-3.2,cy-r-3),(cx+3.2,cy-r-3),(cx,cy-r-3-largo)]),360/nr*i,(cx,cy)) for i in range(nr)])
    return unary_union([d,rayos])
def corona_triangulos(cx,cy,r0,r1,n):
    banda=Point(cx,cy).buffer(r1,128).difference(Point(cx,cy).buffer(r0,128)); s=(r1-r0)*.62; rm=(r0+r1)/2; hue=[]
    for i in range(n):
        a=2*math.pi*i/n; x,y=cx+rm*math.sin(a),cy-rm*math.cos(a); hue.append(R(tri(x,y,s,math.degrees(a)+(180 if i%2 else 0)),.8))
    return banda.difference(unary_union(hue))
SEP=3.2  # separación entre capas (hueco), en unidades de 200
def apilar(capas):
    """capas de atrás hacia delante: cada una se recorta por las de delante más la separación."""
    out=[]
    for i,g in enumerate(capas):
        delante=unary_union(capas[i+1:]) if i+1<len(capas) else None
        out.append(g if delante is None or delante.is_empty else g.difference(delante.buffer(SEP)))
    return unary_union(out)
def A_sello():
    c=(100,100); aro=Point(*c).buffer(97,128).difference(Point(*c).buffer(92,128))
    corona=corona_triangulos(100,100,72,88,28)
    dentro=Point(*c).buffer(66,128)
    s=sol(100,84,19,14,9)
    mar=unary_union([onda(146,3.5,20,180,3,5),onda(158,3.5,20,180,3,5,math.pi)]).intersection(dentro)
    ag=agave(100,142,1.0)
    tierra=box(30,138,170,144)
    escena=apilar([s,tierra,mar,ag]).intersection(dentro.buffer(-1))
    return unary_union([aro,corona,escena])
def B_alambique():
    # arco de palenque con alambique de barro (olla, montera, serpentín) y agaves detrás
    arco=unary_union([box(30,70,170,190),Point(100,70).buffer(70,128).intersection(box(0,0,200,70))])
    marco=arco.difference(arco.buffer(-7)); interior=arco.buffer(-13)
    banda=arco.buffer(-13).difference(arco.buffer(-27)).intersection(box(0,0,200,78))
    hue=[R(tri(100+50*math.sin(a),70-50*math.cos(a)*1,8.5,math.degrees(a)+(180 if i%2 else 0)),.8) for i,a in enumerate([math.radians(-80+160*k/12) for k in range(13)])]
    banda=banda.buffer(0)
    banda=banda.difference(unary_union(hue))
    ag=unary_union([agave(60,150,.55,7),agave(140,150,.55,7)])
    olla=R(unary_union([Point(100,140).buffer(30,64),box(84,104,116,120)]),3)
    montera=R(Polygon([(86,104),(114,104),(108,86),(92,86)]),2)
    tubo=LineString([(108,92),(136,82),(152,98),(152,118)]).buffer(4,cap_style=1,join_style=1)
    fuego=unary_union([R(tri(88,178,12),1),R(tri(100,176,15),1),R(tri(112,178,12),1)])
    gota=R(unary_union([Point(152,128).buffer(4,32),Polygon([(148,127),(156,127),(152,120)])]),.5)
    base=box(46,166,154,170)
    escena=apilar([ag,base,tubo,olla,montera,fuego,gota]).intersection(interior)
    return unary_union([marco,banda.difference(escena.buffer(SEP)),escena])
def C_jima():
    # piña de agave labrada (su escamado de rombos ya es el calado), coa cruzada y sol detrás
    s=sol(100,58,26,18,12)
    coa=unary_union([LineString([(36,176),(78,118)]).buffer(4,cap_style=1),R(Polygon([(26,184),(44,170),(40,190),(28,196)]),1.5)])
    pina=affinity.scale(Point(100,126).buffer(46,96),1,.95)
    malla=unary_union([LineString([(x,60),(x+120,200)]).buffer(1.6) for x in range(-40,200,14)]+[LineString([(x,60),(x-120,200)]).buffer(1.6) for x in range(0,260,14)])
    pina_l=pina.difference(malla)
    tocones=unary_union([R(affinity.rotate(box(94,62,106,94),a,(100,96)),2) for a in (-50,-25,0,25,50)])
    marco=Point(100,104).buffer(92,128).difference(Point(100,104).buffer(86,128))
    escena=apilar([s,coa,tocones,pina_l])
    return unary_union([marco,escena.intersection(Point(100,104).buffer(82,128))])
D={'a':('A · Sello del palenque','Corona de triángulos calados (el bordado), y dentro: sol, tierra, agave y el oleaje de los dos mares del Istmo.',A_sello),
   'b':('B · Alambique en el arco','Un arco de palenque con banda calada. Dentro, el oficio: olla de barro con montera y serpentín, fuego, la gota del destilado y agaves.',B_alambique),
   'c':('C · Jima','La piña de agave con su escamado en rombos (el calado nace de la planta), la coa del jimador cruzada y el sol detrás.',C_jima)}
def svg(g):
    def ring(c): return 'M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in list(c.coords)[:-1])+'Z'
    ps=[g] if g.geom_type=='Polygon' else [p for p in g.geoms if p.geom_type=='Polygon']
    d=''.join(ring(p.exterior)+''.join(ring(i) for i in p.interiors) for p in ps)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="{d}"/></svg>'
if __name__=='__main__':
    for k,(t,i,f) in D.items(): open(f'{k}.svg','w').write(svg(f().simplify(.15)))
    cel=lambda k,z,bg,fg: f'<div class=m style="width:{z+28}px;height:{z+28}px;background:{bg};color:{fg}"><div style="width:{z}px;height:{z}px">{open(k+".svg").read()}</div></div>'
    h=['<!doctype html><meta charset=utf-8><title>App · emblema · ronda 3</title><style>body{margin:0;padding:28px;background:#E9E6E0;font:14px/1.45 system-ui,sans-serif;color:#29211D}h1{font-size:22px;margin:0}section{display:grid;grid-template-columns:250px auto;gap:18px;margin:24px 0;align-items:center}h2{font-size:16px;margin:0}p{margin:4px 0 0;color:#5f544c}.f{display:flex;gap:10px;align-items:end}.m{border-radius:18px;display:grid;place-items:center}.m svg{width:100%;height:100%;display:block}</style><h1>Emblema de la app · ronda 3 · desde cero, labrado</h1><div>Una sola tinta, varios elementos que cuentan el oficio. Tamaños 260, 96 y 48 px. Por debajo de 48 px hará falta una versión reducida.</div>']
    for k,(t,i,f) in D.items():
        h.append(f'<section><div><h2>{t}</h2><p>{i}</p></div><div class=f>{cel(k,260,"#67041F","#DFA015")}{cel(k,96,"#67041F","#DFA015")}{cel(k,48,"#67041F","#DFA015")}{cel(k,260,"#FAF6F3","#29211D")}{cel(k,96,"#FAF6F3","#29211D")}</div></section>')
    open('banco.html','w').write(''.join(h))
