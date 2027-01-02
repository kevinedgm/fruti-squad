# Marca Serie: trazos del símbolo y la palabra. python3 gen.py → svg/ y logo.html (necesita ../fuentes, no versionada)
import os,math
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
os.chdir(os.path.dirname(os.path.abspath(__file__)));os.makedirs('svg',exist_ok=True)
S=math.tan(math.radians(7))   # inclinación de la letra; la comparten las rayas
B=math.tan(math.radians(19))  # bajada de la quinta raya
V='#D4FF1A';G='#15181A';H='#F3F6EE'
fm=lambda ps:''.join('M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in p)+'Z' for p in ps if p)
def corta(p,f):   # recorta un polígono a f>=0
    o=[]
    for a,b in zip(p,p[1:]+p[:1]):
        u,v=f(a),f(b)
        if u>=0:o.append(a)
        if u*v<0:t=u/(u-v);o.append((a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1])))
    return o
def cuenta(n,w=13,e=10.5,t=17,g=5.5,vol=9,alto=84,r4=4):
    """n rayas de 0 a 5. Con cinco, la quinta cruza en bajada y corta a las otras."""
    X=lambda x,y:x+S*(alto-y);an=r4*w+(r4-1)*e;cx=an/2+S*alto/2;cy=alto/2
    ray=[[(X(i*(w+e),0),0),(X(i*(w+e),0)+w,0),(X(i*(w+e),alto)+w,alto),(X(i*(w+e),alto),alto)] for i in range(min(n,r4))]
    if n<5:return ray
    m=t/2/math.cos(math.atan(B));eje=lambda p:p[1]-cy-B*(p[0]-cx);k=m+g/math.cos(math.atan(B))
    r=[q for p in ray for q in(corta(p,lambda a:-eje(a)-k),corta(p,lambda a:eje(a)-k))]
    def punta(x0,d):  # extremo cortado con la misma inclinación de las rayas
        x=(x0+S*(alto-(cy-B*cx+d)))/(1+S*B);return(x,cy+B*(x-cx)+d)
    return r+[[punta(-vol,-m),punta(an+vol,-m),punta(an+vol,m),punta(-vol,m)]]
def caja(ps):
    x=[a for p in ps for a,_ in p];y=[b for p in ps for _,b in p];return min(x),min(y),max(x)-min(x),max(y)-min(y)
GR=cuenta(5);CH=cuenta(5,w=17,e=15,t=19,g=8,vol=7,r4=3)   # CH: hasta 24 px, con una raya menos para que no se empaste
f=TTFont('../fuentes/BarlowCondensed-ExtraBoldItalic.ttf');gs=f.getGlyphSet();cm=f.getBestCmap()
def palabra(x0,base,esc):
    o='';x=0
    for ch in 'Serıe':
        p=SVGPathPen(gs,lambda v:f'{v:.2f}'.rstrip('0').rstrip('.'));gs[cm[ord(ch)]].draw(TransformPen(p,(esc,0,0,-esc,x0+x*esc,base)));o+=p.getCommands()
        if ch=='ı':
            a=x+57;w=149   # el punto es un tramo de raya, recto: inclinado se leía como acento
            q=lambda dx,y:(a+dx+S*(y-517),y)
            pts=[q(0,712),q(w,712),q(w,572),q(0,572)];o+=fm([[(x0+u*esc,base-v*esc) for u,v in pts]])
        x+=gs[cm[ord(ch)]].width-4
    return o,x*esc
def svg(n,vb,c,lab='Serie'):
    t=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{" ".join(f"{v:.2f}" for v in vb)}" role="img" aria-label="{lab}">{c}</svg>';open(f'svg/{n}.svg','w').write(t);return t
P=lambda d,c='currentColor':f'<path fill="{c}" d="{d}"/>'
def mueve(ps,x,y,k=1):return[[(a*k+x,b*k+y) for a,b in p] for p in ps]
bx,by,bw,bh=caja(GR)
svg('simbolo',(bx,by,bw,bh),P(fm(GR)));c=caja(CH);svg('simbolo-chico',c,P(fm(CH)))
for n in range(1,6):svg(f'cuenta-{n}',(bx,by,bw,bh),P(fm(cuenta(n))),f'{n} series' if n>1 else '1 serie')
k=.1235;w0,wa=palabra(0,0,k);ce=.700*k*1000
d,an=palabra(0,ce+4,k);svg('palabra',(-1,-2,an+2,ce+8),P(d))
# horizontal: el símbolo mide lo que la mayúscula
kk=ce/bh;s=mueve(GR,-bx*kk,4-by*kk,kk);d,an=palabra(bw*kk+18,ce+4,k)
for n,a,b in(('logo',None,None),('logo-oscuro',V,H),('logo-claro',G,G)):svg(n,(0,-2,bw*kk+18+an+2,ce+8),P(fm(s),a or'currentColor')+P(d,b or'currentColor'))
# íconos: recorte libre de 20 % por lado para el modo maskable
def icono(n,ps,fo,ti,z,r=0):
    x,y,w,h=caja(ps);k=512*z/max(w,h);svg(n,(0,0,512,512),f'<rect width="512" height="512" rx="{r}" fill="{fo}"/>'+P(fm(mueve(ps,256-(x+w/2)*k,256-(y+h/2)*k,k)),ti))
icono('icono',GR,V,G,.66,112);icono('icono-maskable',GR,V,G,.54);icono('icono-apple',GR,V,G,.62);icono('favicon',CH,V,G,.78,96)
print('símbolo',f'{bw:.1f}×{bh:.1f}','palabra',f'{an:.1f}',sum(os.path.getsize('svg/'+x) for x in os.listdir('svg')),'bytes')
import re,json
L=lambda n:open(f'svg/{n}.svg').read()
h=open('pagina.html').read().replace('{{cuentas}}',json.dumps([L(f'cuenta-{i}') for i in range(1,6)]))
h=re.sub(r'\{\{i:([\w-]+)\}\}',lambda m:re.sub(r'^<svg[^>]*>|</svg>$','',L(m[1])),h);h=re.sub(r'\{\{([\w-]+)\}\}',lambda m:L(m[1]),h);open('logo.html','w').write(h)
