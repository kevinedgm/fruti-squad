# Sellos de las áreas de Nisa Nabani · r01 (2026-12-29). Uso: python3 gen.py → svg/<idea>-<area>[-oscuro].svg y propuesta.html
# Geometría propia: del logotipo solo se toman los dos colores y la idea de onda y muestra. El logotipo no se copia ni se guarda aquí.
import os,json,base64
D=os.path.dirname(os.path.abspath(__file__));AZ,LI,BL='#24346A','#C1D224','#FFFFFF'
CU='M21 0 H79 A21 21 0 0 1 100 21 V79 A21 21 0 0 1 79 100 H21 A21 21 0 0 1 0 79 V21 A21 21 0 0 1 21 0 Z'
BOX='maskUnits="userSpaceOnUse" x="-40" y="-40" width="180" height="180"'
P=lambda d,c,x='':f'<path d="{d}" fill="{c}" {x}/>'
T=lambda d,c,w,x='':f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
GOTA='M50 7 C50 7 85 43 85 63 A35 35 0 0 1 15 63 C15 43 50 7 50 7 Z'
COPA='M24 9 H76 C81 30 82 62 55 65 V83 H68 A5 5 0 0 1 68 93 H32 A5 5 0 0 1 32 83 H45 V65 C18 62 19 30 24 9 Z'
MANZ='M50 32 C62 22 91 22 91 53 C91 77 74 96 62 96 C57 96 54 93 50 93 C46 93 43 96 38 96 C26 96 9 77 9 53 C9 22 38 22 50 32 Z'
HOJA='M52 25 C51 9 64 1 80 3 C80 18 69 27 52 25 Z'
def onda(y,a=7): return f'M-20 {y} C-8 {y-a*2} 6 {y-a*2} 18 {y} S44 {y+a*2} 56 {y} S82 {y-a*2} 94 {y} S114 {y+a} 130 {y}'
rell=lambda y,a=7:onda(y,a)+' V140 H-20 Z'
def cerca(k,i):   # 1 · objeto grande en el cuadro azul; lo lima siempre es la muestra
    m=f'<mask id="t{i}" {BOX}><rect x="-40" y="-40" width="180" height="180" fill="#fff"/>%s</mask>'
    clip=f'<clipPath id="c{i}"><path d="{CU}"/></clipPath>';filo=f'<path clip-path="url(#c{i})" d="{CU}" fill="none" stroke="{AZ}" stroke-width="7"/>'
    if k=='aguas': o=dict(ob=GOTA,dentro=(60,6));
    if k=='bebidas': o=dict(ob=COPA,dentro=(36,4))
    if k in('aguas','bebidas'):
        d,(y,a)=o['ob'],o['dentro'];lim='' if k=='aguas' else ' '
        corte=P(rell(y,a),'#000')+T(onda(y,a),'#000',9)
        d2=clip+f'<clipPath id="o{i}"><path d="{d}"/></clipPath>'
        if k=='aguas': cuerpo=f'<mask id="a{i}" {BOX}><rect x="-40" y="-40" width="180" height="180" fill="#fff"/>{corte}</mask><path d="{d}" fill="{BL}" mask="url(#a{i})"/><g clip-path="url(#o{i})">{P(rell(y,a),LI)}</g>'
        else:
            caz='M29.5 14 H70.5 C75 33 74 58 50 58 C26 58 25 33 29.5 14 Z'
            d2+=f'<clipPath id="z{i}"><path d="{caz}"/></clipPath>'
            cuerpo=f'<mask id="a{i}" {BOX}><path d="{d}" fill="#fff"/><path d="{caz}" fill="#000"/></mask><path d="{d}" fill="{BL}" mask="url(#a{i})"/><g clip-path="url(#z{i})">{P(rell(32,4),LI)}</g>'
    if k=='alimentos': d2=clip;cuerpo=P(MANZ,BL)+P(HOJA,LI)
    if k=='suelos':
        d2=clip;cuerpo=f'<g clip-path="url(#c{i})">{P(rell(66,5),BL)}{T(onda(85,5),AZ,6)}</g>'+T('M50 62 V45',LI,8)+P('M50 40 C28 42 18 30 17 14 C38 13 50 22 50 40 Z',LI)+P('M50 47 C50 29 62 21 83 22 C82 38 71 48 50 47 Z',LI)
    if k=='aguas': cuerpo=f'<g transform="translate(50 49) scale(.9) translate(-50 -52.5)">{cuerpo}</g>'
    return d2,P(CU,AZ)+cuerpo+filo
def matraz(k,i,osc):   # 2 · el mismo matraz para las cuatro; cambia la muestra
    A,B=(BL,AZ) if osc else (AZ,BL)
    M='M36 4 H64 A5 5 0 0 1 64 14 H62 V34 L89 82 A10 10 0 0 1 80 97 H20 A10 10 0 0 1 11 82 L38 34 V14 H36 A5 5 0 0 1 36 4 Z'
    f=f'translate(50 60) scale(%s) translate(-50 -50)'
    dib={'aguas':P(GOTA,B,f'transform="{f%.42}"'),'bebidas':P('M24 9 H76 C81 30 82 62 55 65 V83 H68 A5 5 0 0 1 68 93 H32 A5 5 0 0 1 32 83 H45 V65 C18 62 19 30 24 9 Z',B,f'transform="{f%.42}"'),'alimentos':f'<g transform="{f%.42}">{P(MANZ,B)}{P(HOJA,B)}</g>',
     'suelos':f'<g transform="translate(50 61) scale(.42) translate(-50 -46)">{T("M50 82 V50",B,11)}{P("M50 44 C28 46 18 32 17 14 C38 13 50 24 50 44 Z",B)}{P("M50 54 C50 34 62 25 83 26 C82 43 71 55 50 54 Z",B)}</g>'}[k]
    return f'<clipPath id="q{i}"><path d="{M}"/></clipPath><mask id="w{i}" {BOX}><rect x="-40" y="-40" width="180" height="180" fill="#fff"/>{P(rell(87,3),"#000")}{T(onda(87,3),"#000",7)}</mask>',f'<path d="{M}" fill="{A}" mask="url(#w{i})"/><g clip-path="url(#q{i})">{P(rell(87,3),LI)}</g>'+dib
def cinta(k,i,osc):   # 3 · dos cintas que se cruzan: el contorno en azul y la onda lima, una encima y otra debajo
    A=BL if osc else AZ
    con={'aguas':'M50 8 C50 8 80 41 80 61 A30 30 0 0 1 20 61 C20 41 50 8 50 8 Z','bebidas':'M26 9 H74 C80 34 78 62 50 62 C22 62 20 34 26 9 Z M50 62 V91 M32 91 H68','alimentos':'M50 34 C62 24 86 26 86 54 C86 74 72 92 61 92 C56 92 54 89 50 89 C46 89 44 92 39 92 C28 92 14 74 14 54 C14 26 38 24 50 34 Z M50 33 C50 20 57 10 69 8','suelos':'M50 62 V38 M50 42 C30 43 21 30 20 13 C39 13 50 23 50 42 Z M50 54 C50 34 62 26 81 26 C80 43 70 55 50 54 Z'}[k]
    y={'aguas':62,'bebidas':34,'alimentos':60,'suelos':74}[k];o=f'M-1 {y+7} C10 {y-15} 26 {y-15} 40 {y} S72 {y+15} 101 {y-9}'
    if k=='suelos': return '',T(con,A,9.5)+T(o,LI,10.5)+T(f'M8 {y+21} C18 {y+3} 30 {y+5} 42 {y+16} S72 {y+30} 94 {y+8}',A,9.5)
    full='<rect x="-40" y="-40" width="180" height="180" fill="#fff"/>'
    df=f'<clipPath id="l{i}"><rect x="-40" y="-40" width="90" height="180"/></clipPath><clipPath id="r{i}"><rect x="50" y="-40" width="90" height="180"/></clipPath><mask id="x{i}" {BOX}>{full}<g clip-path="url(#l{i})">{T(o,"#000",18)}</g></mask><mask id="y{i}" {BOX}>{full}<g clip-path="url(#r{i})">{T(con,"#000",17)}</g></mask>'
    return df,f'<g mask="url(#x{i})">{T(con,A,9.5)}</g><g mask="url(#y{i})">{T(o,LI,10.5)}</g>'
AREAS={'aguas':'Aguas','bebidas':'Bebidas alcohólicas','alimentos':'Alimentos','suelos':'Suelos'};IDEAS=['cerca','matraz','cinta']
def svg(j,k,osc=False):
    i=f'{j}{k}{int(osc)}';d,b=cerca(k,i) if j=='cerca' else (matraz if j=='matraz' else cinta)(k,i,osc)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{"0 0 100 100" if j!="cinta" else "-6 -3 112 112"}" role="img" aria-label="{AREAS[k]}"><defs>{d}</defs>{b}</svg>'
u=lambda s:'data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode()
if __name__=='__main__':
    os.makedirs(D+'/svg',exist_ok=True);G={}
    for j in IDEAS:
        G[j]={}
        for k in AREAS:
            v=[svg(j,k),svg(j,k,True)];G[j][k]=[u(x) for x in v];open(f'{D}/svg/{j}-{k}.svg','w').write(v[0])
            if j!='cerca': open(f'{D}/svg/{j}-{k}-oscuro.svg','w').write(v[1])
    if os.path.exists(D+'/plantilla.html'): open(D+'/propuesta.html','w').write(open(D+'/plantilla.html').read().replace('/*DATOS*/','const G='+json.dumps(G)+';'))
