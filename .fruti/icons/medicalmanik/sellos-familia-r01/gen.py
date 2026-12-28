# Sellos · familia r01 (2026-12-28): MedicalManik al frente y las aplicaciones como complemento. Uso: python3 gen.py → svg/<trat>-<app>.svg, svg/madre.svg
import os,re,importlib.util
D=os.path.dirname(os.path.abspath(__file__));sp=importlib.util.spec_from_file_location('fu',D+'/../sellos-f-r01/gen.py');fu=importlib.util.module_from_spec(sp);sp.loader.exec_module(fu)
# degradado medido en el logotipo (diagonal: abajo izquierda → arriba derecha)
LOGO=[(.25,'#1D4B9D'),(.4,'#2467AE'),(.51,'#2F7DB8'),(.66,'#3C9EC4'),(.8,'#4AC0D3'),(1,'#4DC5D5')]
# en las aplicaciones el turquesa se recorre hacia la esquina, para que el dibujo blanco conserve 3:1
APPS=[(.25,'#1D4B9D'),(.55,'#276DB0'),(.76,'#2F7DB8'),(1,'#4DC5D5')]
AZ,PZ='#22499A','#1F7FA6'
def grad(i,st): return f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="0" y1="100" x2="100" y2="0">'+''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in st)+'</linearGradient>'
def madre(): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="MedicalManik"><defs>{grad("g",LOGO)}<clipPath id="k"><path d="{fu.CU}"/></clipPath></defs><path d="{fu.CU}" fill="url(#g)"/><path clip-path="url(#k)" d="{fu.M_ORIGINAL}" fill="#F8FAFD"/></svg>'
def app(t,k,eme=True,dib=True):
    d,p,_=fu.APP[k];i=f'{t}{k}';luz=t=='luz';f=f'url(#g{i})' if luz else AZ;pz=PZ if luz else AZ
    cor=fu.FON+(fu.pieza(p,'#000',True) if p and p!='tarjeta' else '')
    df=f'<clipPath id="c{i}"><path d="{d}"/></clipPath><mask id="m{i}" {fu.CAJA}>{cor}</mask>'+(grad('g'+i,APPS) if luz else '');atras=''
    if p=='tarjeta':
        df+=f'<mask id="t{i}" {fu.CAJA}>{fu.FON}<path d="{d}" fill="#000" stroke="#000" stroke-width="10"/></mask>';atras=f'<g mask="url(#t{i})"><path transform="translate(12 -12)" d="{d}" fill="{pz}"/></g>'
    m=f'<path clip-path="url(#c{i})" d="{fu.M_ORIGINAL}" fill="#fff" fill-opacity="{.12 if luz else .16}"/>' if eme else ''
    x=f'<path d="{fu.INT[k]}" fill="#F8FAFD" fill-rule="evenodd"/>' if dib else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-8 -18 126 126" role="img" aria-label="{k}"><defs>{df}</defs>{atras}<g mask="url(#m{i})"><path d="{d}" fill="{f}"/>{m}{x}</g>{fu.pieza(p,pz) if p and p!="tarjeta" else ""}</svg>'
if __name__=='__main__':
    os.makedirs(D+'/svg',exist_ok=True);w=lambda n,s:open(f'{D}/svg/{n}.svg','w').write(s);w('madre',madre())
    for t in('luz','liso'):
        for k in [k for k in fu.APP if k!='prevent']: w(f'{t}-{k}',app(t,k));w(f'{t}-{k}-sinm',app(t,k,False))
