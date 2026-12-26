# Logo completo ISTMEÑO (app): símbolo Jícara + nombre en trazos. La tilde de la Ñ es la onda del símbolo.
import sys,math,os; sys.dont_write_bytecode=True
A=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A+'/../../isotipo/'+x for x in ('i04','i03','i02')]
from jicara import V
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
from shapely.geometry import Polygon,LineString
from shapely.ops import unary_union
from shapely import affinity
class P(BasePen):
    def __init__(s,g): super().__init__(g); s.c=[]
    def _moveTo(s,p): s.c.append([p])
    def _lineTo(s,p): s.c[-1].append(p)
    def _curveToOne(s,a,b,c):
        o=s.c[-1][-1]; s.c[-1]+=[tuple((1-t)**3*o[i]+3*(1-t)**2*t*a[i]+3*(1-t)*t*t*b[i]+t**3*c[i] for i in (0,1)) for t in [k/24 for k in range(1,25)]]
    def _qCurveToOne(s,a,c):
        o=s.c[-1][-1]; s.c[-1]+=[tuple((1-t)**2*o[i]+2*(1-t)*t*a[i]+t*t*c[i] for i in (0,1)) for t in [k/24 for k in range(1,25)]]
def nombre(fuente,track=0,alto=100):
    """ISTMEÑO con altura de mayúscula = alto; origen arriba a la izquierda. Devuelve letras y tilde."""
    f=TTFont(f'{A}/../../../fuentes/tipos/{fuente}.ttf'); gs=f.getGlyphSet(); cm=f.getBestCmap(); x=0; L=[]
    for ch in 'ISTMENO':
        n=cm[ord(ch)]; pen=P(gs); gs[n].draw(pen); S=lambda c:sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(c,c[1:]+c[:1]))
        cs=[c for c in pen.c if len(c)>2]; sg=S(max(cs,key=lambda c:abs(S(c))))
        g=unary_union([Polygon(c).buffer(0) for c in cs if S(c)*sg>0]).difference(unary_union([Polygon(c).buffer(0) for c in cs if S(c)*sg<0]))
        if ch=='E':   # E propia: la de la fuente trae un quiebre en el asta que en pequeño parece defecto
            from shapely.geometry import box
            g=unary_union([box(72,0,270,750),box(72,0,722,166),box(72,582,716,750),box(72,300,692,450)])
        L.append((ch,affinity.translate(g,x,0))); x+=gs[n].width+track*f['head'].unitsPerEm
    H=next(g for c,g in L if c=='E').bounds; k=alto/(H[3]-H[1]); x0=L[0][1].bounds[0]
    T=lambda g:affinity.affine_transform(g,[k,0,0,-k,-x0*k,H[3]*k]); L=[(c,T(g)) for c,g in L]
    N=next(g for c,g in L if c=='N').bounds; I=L[0][1].bounds; gr=I[2]-I[0]          # grosor del asta
    w=(N[2]-N[0])*.80; cx=(N[0]+N[2])/2; a=alto*.062; gt=gr*.72; cy=-alto*.115-a-gt/2
    # misma onda que el símbolo: sube a la izquierda, baja a la derecha
    til=LineString([(cx-w/2+gt/2+(w-gt)*i/80,cy-a*math.sin(2*math.pi*i/80)) for i in range(81)]).buffer(gt/2,32)
    r=alto*.028; return unary_union([g.buffer(-r,32).buffer(r,32) for _,g in L]),til   # esquinas suaves, como las puntas del símbolo
def camino(g):
    ps=[g] if g.geom_type=='Polygon' else list(g.geoms); r=lambda c:'M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in list(c.coords)[:-1])+'Z'
    return ''.join(r(p.exterior)+''.join(map(r,p.interiors)) for p in ps)
def simbolo(alto,x=0,y=0,tipo='jicara'):
    g=V[tipo]; b=g.bounds; k=alto/(b[3]-b[1]); return affinity.translate(affinity.scale(g,k,k,origin=(0,0)),x-b[0]*k,y-b[1]*k)
def armar(modo,fuente='Unbounded-700',track=.01):
    l,t=nombre(fuente,track); w=l.bounds[2]
    if modo=='horizontal': s=simbolo(176,0,-60); d=s.bounds[2]+46; l,t=[affinity.translate(q,d,0) for q in (l,t)]
    elif modo=='vertical': s=simbolo(300); s=affinity.translate(s,w/2-(s.bounds[0]+s.bounds[2])/2,0); l,t=[affinity.translate(q,0,300+92) for q in (l,t)]
    else: s=None
    return s,unary_union([l,t])
def svg(modo,fuente='Unbounded-700',track=.01,cs='currentColor',cn='currentColor',m=0):
    s,n=armar(modo,fuente,track); al=unary_union([x for x in (s,n) if x is not None]).bounds
    vb=f'{al[0]-m:.1f} {al[1]-m:.1f} {al[2]-al[0]+2*m:.1f} {al[3]-al[1]+2*m:.1f}'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="ISTMEÑO">'+(f'<path fill="{cs}" d="{camino(s.simplify(.05))}"/>' if s is not None else '')+f'<path fill="{cn}" fill-rule="evenodd" d="{camino(n.simplify(.05))}"/></svg>'
if __name__=='__main__':
    for m in ('horizontal','vertical','nombre'): open(f'{A}/istmeno-app-{m}.svg','w').write(svg(m))
