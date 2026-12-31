# Insignias de membresía (solo bebidas alcohólicas) · Nisa Nabani · r01. Uso: python3 gen.py <Poppins-Bold.ttf>
# Hexágono = membresía. Metal = familia, pencas del agave = avance de familia, número = nivel.
import os,sys,math,json
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
F=TTFont(os.path.abspath(sys.argv[1]));os.chdir(os.path.dirname(os.path.abspath(__file__)))
GS=F.getGlyphSet();CM=F.getBestCmap()
# aro, cara, cara con luz, tinta, pencas
FAM={'hierro':('Hierro',1,'#2B303B','#4A515F','#5B6372','#FFFFFF',2),'cobre':('Cobre',6,'#6E2A10','#A84A22','#BA5A30','#FFFFFF',3),'bronce':('Bronce',11,'#443309','#6F5720','#806729','#FFFFFF',5),'plata':('Plata',16,'#5F6B7E','#B4BECC','#CAD2DD','#141B33',7),'oro':('Oro',21,'#8A5A00','#EDB420','#F8C94A','#2E1F00',9),'platino':('Platino',26,'#052A76','#D3E0EE','#EAF1F8','#052A76',11),'diamante':('Diamante',30,'#052A76','#7CCBEE','#B5E5F8','#052A76',11)}
RANGO=[(11,20),(21,30),(31,40),(41,50),(51,60),(61,70),(71,80),(81,90),(91,100),(101,120),(121,140),(141,160),(161,180),(181,200),(201,250),(251,300),(301,350),(351,400),(401,450),(451,500),(501,550),(551,600),(601,650),(651,700),(701,750),(751,800),(801,850),(851,900),(901,1000),(1001,10000)]
def fam(n): return [k for k,v in FAM.items() if v[1]<=n][-1]
def nombre(n): return 'Diamante' if n==30 else f'{FAM[fam(n)][0]} {n}'
def hexa(r,rr,c,ex=''):   # hexágono de puntas arriba, esquinas redondeadas
    q=[(50+r*math.sin(math.radians(60*i)),50-r*math.cos(math.radians(60*i))) for i in range(6)];d=''
    for i,(x,y) in enumerate(q):
        a,b=q[i-1],q[(i+1)%6];p=lambda o:(x+(o[0]-x)*rr/r,y+(o[1]-y)*rr/r);s,e=p(a),p(b)
        d+=f'{"M" if i==0 else "L"}{s[0]:.2f} {s[1]:.2f} Q{x:.2f} {y:.2f} {e[0]:.2f} {e[1]:.2f} '
    return f'<path d="{d}Z" fill="{c}"{ex}/>'
def num(t,cy,alto,c):
    s=alto/BP['yMax'];adv=[GS[CM[ord(x)]].width for x in t];bp=BoundsPen(GS);x=0;o=''
    for ch,w in zip(t,adv): GS[CM[ord(ch)]].draw(TransformPen(bp,(1,0,0,1,x,0)));x+=w
    x0=50-(bp.bounds[0]+bp.bounds[2])/2*s
    for ch,w in zip(t,adv):
        p=SVGPathPen(GS,ntos=lambda v:f'{v:.2f}'.rstrip('0').rstrip('.'));GS[CM[ord(ch)]].draw(TransformPen(p,(s,0,0,-s,x0,cy+alto/2)));o+=p.getCommands();x0+=w*s
    return f'<path d="{o}" fill="{c}"/>'
b=BoundsPen(GS);GS[CM[ord('1')]].draw(b);BP={'yMax':b.bounds[3]}
def agave(n,c,corte,base=54,esc=1):   # pencas de afuera hacia el centro
    if n==2:
        return ''.join(f'<g transform="rotate({a} 50 {base})"><path d="M50 {base-h} C{50+w} {base-h*.6:.1f} {50+w} {base-h*.25:.1f} 50 {base} C{50-w} {base-h*.25:.1f} {50-w} {base-h*.6:.1f} 50 {base-h} Z" fill="{c}" stroke="{corte}" stroke-width="1.8"/></g>' for a,h,w in((30,24,6),(-17,33,7)))
    paso={1:0,3:40,5:31,7:25,9:20.5,11:17}[n];m=n//2;o=''
    for i in range(m,-1,-1):
        for sg in((1,-1) if i else (1,)):
            a=sg*i*paso;h=(37-10*(i/max(m,1)) if n>1 else 34)*esc;w=(5.6 if n<7 else 5 if n<9 else 4.4)*esc
            if n==1:w=7.5*esc
            o+=f'<g transform="rotate({a:.1f} 50 {base})"><path d="M50 {base-h:.1f} C{50+w} {base-h*.6:.1f} {50+w} {base-h*.25:.1f} 50 {base} C{50-w} {base-h*.25:.1f} {50-w} {base-h*.6:.1f} 50 {base-h:.1f} Z" fill="{c}" stroke="{corte}" stroke-width="{1.8*esc}" stroke-linejoin="round"/></g>'
    return o
def gema(c,corte,cy=69,e=1): return f'<g transform="translate(50 {cy}) scale({e})"><path d="M-9 -10 H9 L16 -2 L0 14 L-16 -2 Z" fill="{c}"/><path d="M-16 -2 H16 M-6 -2 L0 13 L6 -2 L0 -10 Z" fill="none" stroke="{corte}" stroke-width="1.8" stroke-linejoin="round"/></g>'
def dib(n,m=''):
    k=fam(n);_,_,aro,cara,luz,tin,pen=FAM[k]
    if m=='-1tinta': aro,cara,luz,tin='white','black','black','white'
    o=hexa(49,9,aro)+hexa(42.5,7.5,cara)
    if m!='-1tinta': o+=f'<clipPath id="m{n}{m}">{hexa(42.5,7.5,"#000")}</clipPath><path d="M0 0 H50 V100 H0 Z" fill="{luz}" clip-path="url(#m{n}{m})"/>'
    if m=='-chico': return o+(f'<mask id="p{n}{m}" maskUnits="userSpaceOnUse" x="0" y="0" width="100" height="100">{gema("#fff","#000",48,1.75)}</mask><path d="M0 0 H100 V100 H0 Z" fill="{tin}" mask="url(#p{n}{m})"/>' if n==30 else num(str(n),50,38 if n>9 else 42,tin))
    return o+f'<mask id="p{n}{m}" maskUnits="userSpaceOnUse" x="0" y="0" width="100" height="100">{agave(pen,"#fff","#000",52)}{gema("#fff","#000",71,.98) if n==30 else ""}</mask><path d="M0 0 H100 V100 H0 Z" fill="{tin}" mask="url(#p{n}{m})"/>'+('' if n==30 else num(str(n),71,22,tin))
def svg(n,m=''):
    h='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" focusable="false" aria-hidden="true">'
    if m=='-1tinta': return h+f'<mask id="u{n}" maskUnits="userSpaceOnUse" x="0" y="0" width="100" height="100">{dib(n,m)}</mask><path d="M0 0 H100 V100 H0 Z" fill="currentColor" mask="url(#u{n})"/></svg>'
    return h+dib(n,m)+'</svg>'
def clave(n): return f'{fam(n)}-{n}' if n<30 else 'diamante'
if __name__=='__main__':
    for n in range(1,31):
        for m in('','-chico','-1tinta'): open(f'svg/{clave(n)}{m}.svg','w').write(svg(n,m))
    import base64
    J=[{'nombre':'Sin membresía','desde':0,'hasta':10,'descuento':0,'icono':None}]+[{'nombre':nombre(n),'desde':RANGO[n-1][0],'hasta':RANGO[n-1][1],'descuento':n,'icono':clave(n)} for n in range(1,31)]
    json.dump(J,open('membresias.json','w'),ensure_ascii=False,indent=1)
    def L(h):
        f=lambda c:c/12.92 if c<=.03928 else((c+.055)/1.055)**2.4
        a,b,c=[f(int(h[i:i+2],16)/255) for i in(1,3,5)];return .2126*a+.7152*b+.0722*c
    K=lambda a,b:round((max(L(a),L(b))+.05)/(min(L(a),L(b))+.05),1)
    for k,v in FAM.items(): print(k,'número',K(v[5],v[3]),K(v[5],v[4]),'aro/blanco',K(v[2],'#FFFFFF'))
    u=lambda t:'data:image/svg+xml;base64,'+base64.b64encode(t.encode()).decode()
    A={clave(n)+m:u(svg(n,m)) for n in range(1,31) for m in('','-chico')}
    D=[{'k':k,'n':v[0],'l':[dict(J[n],n=n) for n in range(1,31) if fam(n)==k]} for k,v in FAM.items()]
    if os.path.exists('plantilla.html'): open('membresias.html','w').write(open('plantilla.html').read().replace('/*DATOS*/',f'const A={json.dumps(A)},D={json.dumps(D,ensure_ascii=False)};'))
