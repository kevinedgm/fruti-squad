# Sellos de las áreas de Nisa Nabani · r03 (2026-12-29). Uso: python3 gen.py → svg/ y propuesta.html. Geometría propia.
import os,json,base64
D=os.path.dirname(os.path.abspath(__file__));W='#FFFFFF'
CU='M21 0 H79 A21 21 0 0 1 100 21 V79 A21 21 0 0 1 79 100 H21 A21 21 0 0 1 0 79 V21 A21 21 0 0 1 21 0 Z'
# base, oscuro, claro. Bebidas y Suelos (división Agrícolas): color exacto del manual. Aguas y Alimentos: el del manual (#00B4D8, #F48C06) oscurecido para que el blanco pase de 3:1.
COL={'aguas':('#0C8CB7','#075F7F','#A9E3F5'),'bebidas':('#3D67AE','#264682','#BDD0F2'),'alimentos':('#CE5708','#963C00','#FFD3A6'),'suelos':('#553739','#38221F','#DDB88F')}
AREAS={'aguas':'Aguas','bebidas':'Bebidas alcohólicas','alimentos':'Alimentos','suelos':'Suelos'}
P=lambda d,c,x='':f'<path d="{d}" fill="{c}" {x}/>'
T=lambda d,c,w,x='':f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
C=lambda x,y,r,c:f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
R=lambda x,y,w,h,q,c:f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{q}" fill="{c}"/>'
def probeta(k,b,o,c):   # el objeto del área termina en probeta
    y0={'aguas':48,'bebidas':50,'alimentos':50,'suelos':48}[k]
    tubo=P(f'M36 {y0} H64 V82 A14 14 0 0 1 36 82 Z',W)+P('M41.5 67 C45 64.5 47.5 64.5 50 67 S55 69.5 58.5 67 V82 A8.5 8.5 0 0 1 41.5 82 Z',c)+(P(f'M41.5 {y0+7} H58.5 V63.2 C55 65.7 52.5 65.7 50 63.2 S45 60.7 41.5 63.2 Z',b))
    if k=='aguas': return P('M50 2 C50 2 76 22 76 36 C76 46 69 52 60 54 H40 C31 52 24 46 24 36 C24 22 50 2 50 2 Z',W)+P('M30.6 33 C37 29 43.5 29 50 33 S63 37 69.4 33 C71 41 66 46 58 48 H42 C34 46 29 41 30.6 33 Z',c)+tubo
    if k=='bebidas': return P('M24 5 H76 C80 26 78 50 58 54 H42 C22 50 20 26 24 5 Z',W)+P('M28.6 25 C36 21 43 21 50 25 S64 29 71.6 25 C71 38 66 46 56 48 H44 C34 46 29 38 28.6 25 Z',c)+tubo
    if k=='alimentos': return ''.join(R(x,4,8,34,4,W) for x in(27,39.7,52.3,65))+P('M27 27 H73 V34 C73 46 66 50 62 55 H38 C34 50 27 46 27 34 Z',W)+tubo
    if k=='suelos': return P('M50 4 C62 12 72 21 72 33 V46 A6 6 0 0 1 66 52 H34 A6 6 0 0 1 28 46 V33 C28 21 38 12 50 4 Z',W)+T('M50 19 V40',b,5)+tubo
def plano(k,b,o,c):   # objeto muy de cerca
    if k=='aguas': return R(17,7,46,11,5.5,W)+R(35,14,10,20,0,W)+P('M-10 32 H52 C73 32 83 42 83 57 V63 H61 V59 C61 55 58 53 54 53 H-10 Z',W)+R(57,59,30,8,4,W)+P('M72 71 C72 71 81 81 81 87 A9 9 0 0 1 63 87 C63 81 72 71 72 71 Z',c)
    if k=='bebidas': return P('M25 -6 H43 V24 C43 33 56 37 56 51 V110 H12 V51 C12 37 25 33 25 24 Z',W)+R(12,60,44,22,0,c)+R(25,6,18,5,0,b)+P('M46 45 H92 L87 88 A7 7 0 0 1 80 94 H58 A7 7 0 0 1 51 88 Z',W,f'stroke="{b}" stroke-width="10" paint-order="stroke"')+P('M53.5 62 C60 58 65 58 70 62 S79 65 84.7 62 L82 85 A4 4 0 0 1 78 88 H60 A4 4 0 0 1 56 85 Z',c)
    if k=='alimentos': return P('M6 45 L62 13 A6 6 0 0 1 67 12.5 C83 17 93 30 95 45 Z',c)+f'<clipPath id="mz"><rect x="5" y="51" width="90" height="38" rx="5"/></clipPath><g clip-path="url(#mz)">{R(5,51,90,38,0,W)}{C(29,72,8.5,b)}{C(56,60,5.5,b)}{C(76,78,10,b)}{C(50,90,7,b)}</g>'+C(62,31,5,b)+C(79,37,3.5,b)
    if k=='suelos': return P('M-5 62 C12 54 26 54 42 61 S78 70 105 60 V110 H-5 Z',c)+P('M-5 86 C14 79 30 80 46 86 S80 92 105 84 V110 H-5 Z',o)+C(21,74,3,b)+C(82,77,3.4,b)+C(16,66,2,b)+C(90,69,2,b)+f'<g transform="rotate(14 50 50)"><g stroke="{b}" stroke-width="8" paint-order="stroke" stroke-linejoin="round">{P("M45.5 16 H54.5 V46 H66 A5 5 0 0 1 71 51 V66 C71 78 61 85 50 91 C39 85 29 78 29 66 V51 A5 5 0 0 1 34 46 H45.5 Z",W)}</g>{T("M36 9 H64",W,9.5)}{T("M50 58 V75",b,5)}</g>'
def origen(k,b,o,c):   # de dónde viene la muestra
    if k=='aguas': return P('M-10 62 L30 16 L52 42 L66 27 L112 72 V80 H-10 Z',W)+P('M30 16 L43 31.5 L36 36 L30 31 L23 36 L17.5 30.5 Z',c)+P('M-5 60 C20 54 80 54 105 60 V105 H-5 Z',o)+P('M56 57 C76 61 72 67 52 71 C28 76 26 86 44 105 H98 C78 90 72 82 78 75 C84 68 82 60 56 57 Z',c)
    if k=='bebidas': return P('M27 8 H73 C86 32 86 68 73 92 H27 C14 68 14 32 27 8 Z',W)+T('M42 8 C36 34 36 66 42 92 M58 8 C64 34 64 66 58 92',b,3.4)+P('M22 19 H78 L81 29 H19 Z M19 71 H81 L78 81 H22 Z',c)+C(50,50,10,b)+C(50,50,5,W)
    if k=='alimentos':
        cob='M50 3 C66 14 70 34 68 56 C67 74 60 88 50 94 C40 88 33 74 32 56 C30 34 34 14 50 3 Z'
        gr=''.join(R(x,y,8.4,7.6,3,W) for y in range(2,96,10) for x in(30.4,40.6,50.8,61))
        return f'<clipPath id="mz"><path d="{cob}"/></clipPath><g clip-path="url(#mz)">{gr}</g>'+P('M46 98 C14 92 4 66 9 36 C26 46 44 66 46 98 Z',c,f'stroke="{b}" stroke-width="7" paint-order="stroke"')+P('M54 98 C86 92 96 66 91 36 C74 46 56 66 54 98 Z',c,f'stroke="{b}" stroke-width="7" paint-order="stroke"')
    if k=='suelos':
        s=[(-62,-34),(-14,4),(20,34),(45,55),(66,80),(96,114),(134,162)];h=[(18,23),(29.5,33.5),(39,42.5),(48.5,51.5),(57.5,61),(66.5,70.5),(77,82)]
        return C(50,27,14,c)+P('M-5 40 C20 34 80 34 105 40 V105 H-5 Z',o)+''.join(P(f'M{a} 40 L{d} 40 L{y} 105 L{x} 105 Z',W) for (x,y),(a,d) in zip(s,h))
IDEAS={'probeta':probeta,'plano':plano,'origen':origen}
def svg(j,k):
    b,o,c=COL[k];i=j+k;s=IDEAS[j](k,b,o,c).replace('mz','mz'+i)
    filo=f'<path clip-path="url(#c{i})" d="{CU}" fill="none" stroke="{b}" stroke-width="7"/>' if j!='probeta' else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="{AREAS[k]}"><defs><clipPath id="c{i}"><path d="{CU}"/></clipPath></defs>{P(CU,b)}<g clip-path="url(#c{i})">{s}</g>{filo}</svg>'
if __name__=='__main__':
    os.makedirs(D+'/svg',exist_ok=True);G={}
    for j in IDEAS:
        G[j]={}
        for k in AREAS: s=svg(j,k);open(f'{D}/svg/{j}-{k}.svg','w').write(s);G[j][k]='data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode()
    if os.path.exists(D+'/plantilla.html'): open(D+'/propuesta.html','w').write(open(D+'/plantilla.html').read().replace('/*DATOS*/','const G='+json.dumps(G)+';'))
