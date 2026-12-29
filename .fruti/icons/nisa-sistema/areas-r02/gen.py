# Sellos de las áreas de Nisa Nabani · r02 (2026-12-29). Uso: python3 gen.py → svg/ y propuesta.html. Geometría propia; el logotipo no se copia.
import os,json,base64,math
D=os.path.dirname(os.path.abspath(__file__));AZ,LI,BL,TE='#24346A','#C1D224','#FFFFFF','#E3E8F3'
CU='M21 0 H79 A21 21 0 0 1 100 21 V79 A21 21 0 0 1 79 100 H21 A21 21 0 0 1 0 79 V21 A21 21 0 0 1 21 0 Z'
P=lambda d,c,x='':f'<path d="{d}" fill="{c}" {x}/>'
T=lambda d,c,w,x='':f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
C=lambda x,y,r,c:f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
A=lambda x,y,r,c,w:f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-width="{w}"/>'
R=lambda x,y,w,h,q,c:f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{q}" fill="{c}"/>'
def lente(k,i):   # 1 · lo que se ve al acercarse a la muestra
    if k=='aguas': b=''.join(A(36,63,r,BL,6.5) for r in(23,37,51,65))+C(36,63,11,LI)
    if k=='bebidas': b=''.join(C(*q) for q in[(35,67,19,BL),(68,71,12.5,LI),(62,42,14,BL),(35,33,9.5,LI),(86,50,7,BL),(56,17,6.5,BL),(78,24,5,LI),(15,46,6,BL),(50,90,5,BL)])
    if k=='alimentos':
        b=A(50,50,41,BL,4.5)
        for n in range(8):
            b+=f'<path transform="rotate({n*45} 50 50)" d="M50 43.5 L40.6 21.5 C39.6 18.6 41 16.6 43.4 16 C47.6 14.8 52.4 14.8 56.6 16 C59 16.6 60.4 18.6 59.4 21.5 Z" fill="{LI if n in(1,) else BL}" stroke="{LI if n in(1,) else BL}" stroke-width="2" stroke-linejoin="round"/>'
    if k=='suelos':
        o=lambda y,a:f'M-5 {y} C12 {y-a} 26 {y-a} 42 {y} S78 {y+a} 105 {y-3}'
        f=lambda y1,a1,y2,a2:f'{o(y1,a1)} L105 {y2-3} C78 {y2+a2} 58 {y2+a2} 42 {y2} S12 {y2-a2} -5 {y2} Z'
        b=P(f(25,8,38,9),BL)+P(f(45,9,64,6),LI)+P(f(71,6,110,0),BL)+''.join(C(x,y,r,AZ) for x,y,r in[(30,82,3.6),(47,88,3),(63,83,4),(44,76,2.2),(74,85.5,2)])
    return f'<clipPath id="c{i}"><circle cx="50" cy="50" r="44.5"/></clipPath>',C(50,50,49,AZ)+f'<g clip-path="url(#c{i})">{b}</g>'
def mosaico(k,i):   # 2 · cuatro módulos de círculo y cuadro
    q=lambda x,y,g,c:f'<path transform="rotate({g} {x+25} {y+25})" d="M{x} {y} H{x+50} A50 50 0 0 1 {x} {y+50} Z" fill="{c}"/>'  # cuarto de círculo
    h=lambda x,y,g,c:f'<path transform="rotate({g} {x+25} {y+25})" d="M{x} {y+50} A50 50 0 0 1 {x+50} {y} A50 50 0 0 1 {x} {y+50} Z" fill="{c}"/>'
    if k=='aguas':
        esc=lambda x,y,c:''.join(f'<path d="M{x-r} {y} A{r} {r} 0 0 1 {x+r} {y} Z" fill="{z}"/>' for r,z in((25,AZ),(18.5,TE),(12.5,c)))
        b=''.join([esc(25,33.3,AZ),esc(75,33.3,LI),esc(0,66.6,AZ),esc(50,66.6,AZ),esc(100,66.6,AZ),esc(25,100,LI),esc(75,100,AZ)])
    if k=='bebidas': b='<path d="M0 0 H50 V50 A50 50 0 0 1 0 0 Z" fill="%s"/><path d="M50 0 H100 A50 50 0 0 1 50 50 Z" fill="%s"/><path d="M50 50 V100 H0 A50 50 0 0 1 50 50 Z" fill="%s"/><path d="M50 50 A50 50 0 0 1 100 100 H50 Z" fill="%s"/>'%(AZ,LI,LI,AZ)
    if k=='alimentos': b=h(50,0,0,AZ)+h(0,50,0,AZ)+h(0,0,90,LI)+h(50,50,90,AZ)
    if k=='suelos': b=f'<path d="M0 50 A50 50 0 0 1 50 0 V50 Z" fill="{AZ}"/><path d="M50 50 A50 50 0 0 1 100 0 V50 Z" fill="{LI}"/>'+''.join(f'<rect x="{x}" y="{y}" width="50" height="{z}" fill="{AZ}"/>' for x,y,z in[(0,57,11),(0,75,7),(0,89,11),(50,57,5),(50,69,13),(50,89,11)])
    return f'<clipPath id="c{i}"><rect width="100" height="100" rx="13"/></clipPath>',f'<g clip-path="url(#c{i})">{R(0,0,100,100,0,TE)}{b}</g>'
def ene(k,i):   # 3 · la N: la diagonal es siempre la misma onda lima; los postes son la muestra de cada área
    df=f'<clipPath id="c{i}"><path d="{CU}"/></clipPath>';B=lambda d:P(d,BL,f'stroke="{AZ}" stroke-width="9" stroke-linejoin="round" paint-order="stroke"')
    onda=T('M24 24 C62 24 38 76 76 76',LI,14)
    if k=='aguas':   # dos probetas
        pro=lambda x:B(f'M{x-13} 14 H{x+13} A3 3 0 0 1 {x+13} 20 H{x+10} V76 A10 10 0 0 1 {x-10} 76 V20 H{x-13} A3 3 0 0 1 {x-13} 14 Z');b=onda+pro(25)+pro(75)
    if k=='bebidas':   # botella y vaso
        b=onda+B('M19 13 H29 A2 2 0 0 1 31 15 V32 C31 38 36 39 36 46 V81 A5 5 0 0 1 31 86 H17 A5 5 0 0 1 12 81 V46 C12 39 17 38 17 32 V15 A2 2 0 0 1 19 13 Z')+B('M62 40 H89 L85.5 81 A5.5 5.5 0 0 1 80 86 H71 A5.5 5.5 0 0 1 65.5 81 Z')
    if k=='alimentos':   # dos espigas
        def esp(x):
            g=B(f'M{x} 11 C{x+6} 17 {x+6} 24 {x} 29 C{x-6} 24 {x-6} 17 {x} 11 Z')
            H=[f'M{x+s*1.3} {y+19} C{x+s*1.3} {y+10} {x+s*4.5} {y+5} {x+s*12} {y+3} C{x+s*13} {y+12} {x+s*9.5} {y+18} {x+s*1.3} {y+19} Z' for y in(23,38,53) for s in(1,-1)]
            tallo=f'M{x-1.8} 71 H{x+1.8} V88 H{x-1.8} Z';return g+''.join(map(B,H))+B(tallo)+''.join(P(h,BL) for h in H)
        b=onda+esp(24)+esp(76)
    if k=='suelos':   # dos núcleos de suelo con sus capas
        def nuc(x,cs): return f'<rect x="{x}" y="14" width="22" height="72" rx="5" fill="{AZ}" stroke="{AZ}" stroke-width="9"/><clipPath id="n{i}{x}"><rect x="{x}" y="14" width="22" height="72" rx="5"/></clipPath><g clip-path="url(#n{i}{x})">'+''.join(f'<path d="M{x} {y} q5.5 -3.5 11 0 t11 0 V{y+z} q-5.5 3.5 -11 0 t-11 0 Z" fill="{BL}"/>' for y,z in cs)+'</g>'
        b=onda+nuc(14,[(8,27),(41,7),(54,12),(72,20)])+nuc(64,[(8,14),(28,18),(52,7),(65,27)])
    return df,P(CU,AZ)+f'<g clip-path="url(#c{i})">{b}</g>'
AREAS={'aguas':'Aguas','bebidas':'Bebidas alcohólicas','alimentos':'Alimentos','suelos':'Suelos'};IDEAS={'lente':lente,'mosaico':mosaico,'ene':ene}
def svg(j,k): d,b=IDEAS[j](k,j+k);return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="{AREAS[k]}"><defs>{d}</defs>{b}</svg>'
if __name__=='__main__':
    os.makedirs(D+'/svg',exist_ok=True);G={j:{k:svg(j,k) for k in AREAS} for j in IDEAS}
    for j in G:
        for k in AREAS: open(f'{D}/svg/{j}-{k}.svg','w').write(G[j][k])
    G={j:{k:'data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode() for k,s in v.items()} for j,v in G.items()}
    if os.path.exists(D+'/plantilla.html'): open(D+'/propuesta.html','w').write(open(D+'/plantilla.html').read().replace('/*DATOS*/','const G='+json.dumps(G)+';'))
