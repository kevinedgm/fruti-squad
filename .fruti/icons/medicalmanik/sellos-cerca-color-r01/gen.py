# Acercamiento · color r01 (2026-12-28). Uso: python3 gen.py → svg/<color>-<app>[-chico].svg y propuesta.html
import os,re,json,base64,importlib.util
D=os.path.dirname(os.path.abspath(__file__));sp=importlib.util.spec_from_file_location('og',D+'/../sellos-original-r01/gen.py');og=importlib.util.module_from_spec(sp);sp.loader.exec_module(og)
g=og.g;fu=og.fu;r=og.r;p=og.p;gr=og.gr;CU=og.CU;W='#F8FAFD';AZ='#22499A'
F=dict(og.CERCA);F['farmacia']=[(gr('rotate(-45 50 50)',p('M46.5 25 H10 A25 25 0 0 0 10 75 H46.5 Z')+p('M53.5 25 H75 A25 25 0 0 1 75 75 H53.5 Z')),gr('rotate(-45 50 50)',p('M62 34 H75 A16 16 0 0 1 75 66 H62 Z')),1)]
AZUL=dict(f=g.APPS,o=[(0,W)],m=('#fff',.16));TURQ=dict(f=[(.1,'#0B5E76'),(.6,'#137E95'),(1,'#3DB9C8')],o=[(0,W)],m=('#fff',.15))
COL={ # nombre: fondo, objeto, M, borde
'luz':('Luz del logotipo','El degradado azul a turquesa que ya viste.',AZUL),
'turquesa':('Turquesa profundo','El turquesa toma el mando. Se separa del azul de MedicalManik sin salir de la marca.',TURQ),
'marino':('Noche con luz','Azul muy oscuro y el objeto en turquesa claro. Sobrio, con mucho contraste.',dict(f=[(.1,'#0F1F4B'),(1,'#1F4390')],o=[(0,'#8FE6EE')],m=('#8FE6EE',.13))),
'brillante':('Turquesa brillante','Fondo luminoso y objeto azul marino. Es la más fresca y la que más llama la atención.',dict(f=[(.1,'#4DC5D5'),(1,'#8FE3EA')],o=[(0,'#17346F')],m=('#fff',.34))),
'claro':('Claro con objeto en luz','Fondo celeste muy suave y el degradado del logotipo dentro del objeto. Es la más ligera.',dict(f=[(0,'#D3EEF5'),(1,'#EAF8FB')],o=[(.2,'#1D4B9D'),(1,'#16819C')],m=('#22499A',.09))),
'liso':('Azul liso','El azul del nombre, sin degradado. La luz queda solo para MedicalManik.',dict(f=[(0,AZ)],o=[(0,W)],m=('#fff',.14))),
'dos':('Dos grupos','Azul para atender pacientes y turquesa para llevar el negocio. Aquí el color sí significa algo.',None)}
NEG=('compras','impulsa','grupos')
rec=lambda n,k:COL[n][2] or (TURQ if k in NEG else AZUL)
def grad(i,st,a='0'): return f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="0" y1="100" x2="100" y2="0">'+''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in st)+'</linearGradient>'
def svg(n,k,eme=True):
    R=rec(n,k);i=f'{n}{k}{int(eme)}';neg=lambda s:s.replace('#fff','#000');caja='maskUnits="userSpaceOnUse" x="-30" y="-30" width="160" height="160"'
    df=grad('f'+i,R['f'])+grad('o'+i,R['o'])+f'<clipPath id="c{i}"><path d="{CU}"/></clipPath>';o=''
    for z,(s,q,_) in enumerate(F[k]): df+=f'<mask id="k{i}{z}" {caja}><g fill="#fff">{s}</g><g fill="#000">{neg(q)}</g></mask>';o+=f'<path d="{CU}" fill="url(#o{i})" mask="url(#k{i}{z})"/>'
    m=''
    if eme:
        h=re.sub(r'stroke-width="([\d.]+)"',lambda z:f'stroke-width="{float(z[1])+8}"',neg(''.join(s for s,_,_ in F[k])))
        df+=f'<mask id="h{i}" {caja}><rect x="-30" y="-30" width="160" height="160" fill="#fff"/><g fill="#000" stroke="#000" stroke-width="8">{h}</g></mask>';m=f'<g clip-path="url(#c{i})"><path mask="url(#h{i})" d="{fu.M_ORIGINAL}" fill="{R["m"][0]}" fill-opacity="{R["m"][1]}"/></g>'
    filo=f'<path clip-path="url(#c{i})" d="{CU}" fill="none" stroke="url(#f{i})" stroke-width="7"/>' if R['o'][0][1]==W else ''   # el objeto blanco nunca toca el borde: el cuadro cierra sobre blanco
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="{k}"><defs>{df}</defs><path d="{CU}" fill="url(#f{i})"/>{m}{o}{filo}</svg>'
u=lambda s:'data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode()
if __name__=='__main__':
    os.makedirs(D+'/svg',exist_ok=True)
    for n in COL:
        for k in F: open(f'{D}/svg/{n}-{k}.svg','w').write(svg(n,k));open(f'{D}/svg/{n}-{k}-chico.svg','w').write(svg(n,k,False))
    if os.path.exists(D+'/plantilla.html'):
        G={n:{k:[u(svg(n,k)),u(svg(n,k,False))] for k in F} for n in COL};open(D+'/propuesta.html','w').write(open(D+'/plantilla.html').read().replace('/*DATOS*/',f'const MA="{u(g.madre())}",C={json.dumps({n:v[:2] for n,v in COL.items()},ensure_ascii=False)},G='+json.dumps(G)+';'))
