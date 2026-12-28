# Sellos · familia r02 (2026-12-28): luz del logotipo + M tenue (dirección elegida). Uso: python3 gen.py → svg/<juego>-<app>[-chico].svg y propuesta.html
import os,re,json,base64,importlib.util
D=os.path.dirname(os.path.abspath(__file__))
def mod(n,r): s=importlib.util.spec_from_file_location(n,f'{D}/../{r}/gen.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
fn=mod('fn','sellos-funcion-r01');g=fn.g;fu=g.fu;W='#F8FAFD';OP=.15;AIRE=9
REC={'agenda':'campana','expediente':'estetoscopio','compras':'bolsa','farmacia':'frasco','impulsa':'megafono','grupos':'edificio'}
A={k:(fu.APP[k][0],fu.APP[k][1],fn.P(fu.INT[k])) for k in('agenda','expediente','compras','farmacia','impulsa','grupos','dental','suscripciones')}
B={**A,**{k:fn.X[k][v] for k,v in REC.items()}}
JUEGO={'previo':A,'funcion':B}
def hueco(x): # el dibujo, engordado y en negro: abre aire en la M a su alrededor
    x=re.sub(r'stroke-width="([\d.]+)"',lambda m:f'stroke-width="{float(m[1])+AIRE}"',x);x=re.sub(r'#[0-9A-Fa-f]{6}','#000',x)
    return f'<g stroke="#000" stroke-width="{AIRE}" stroke-linejoin="round">{x}</g>'
def svg(j,k,eme=True,dib=True):
    d,p,x=JUEGO[j][k];i=f'{j[0]}{k}{int(eme)}';asa=p=='asa';tar=p=='tarjeta';pz=None if asa or tar else p
    cor=fu.FON+(fu.pieza(pz,'#000',True) if pz else '');df=g.grad('g'+i,g.APPS)+f'<mask id="m{i}" {fu.CAJA}>{cor}</mask>';at=''
    if tar: df+=f'<mask id="t{i}" {fu.CAJA}>{fu.FON}<path d="{d}" fill="#000" stroke="#000" stroke-width="10"/></mask>';at=f'<g mask="url(#t{i})"><path transform="translate(12 -12)" d="{d}" fill="{g.PZ}"/></g>'
    if asa: at=fn.L('M28 6 C28 -20 72 -20 72 6',8,g.PZ)
    m=''
    if eme: df+=f'<clipPath id="c{i}"><path d="{d}"/></clipPath><mask id="h{i}" {fu.CAJA}>{fu.FON}{hueco(x)}</mask>';m=f'<g clip-path="url(#c{i})"><path mask="url(#h{i})" d="{fu.M_ORIGINAL}" fill="#fff" fill-opacity="{OP}"/></g>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-8 -18 126 126" role="img" aria-label="{k}"><defs>{df}</defs>{at}<g mask="url(#m{i})"><path d="{d}" fill="url(#g{i})"/>{m}{x if dib else ""}</g>{fu.pieza(pz,g.PZ) if pz else ""}</svg>'
u=lambda s:'data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode()
if __name__=='__main__':
    os.makedirs(D+'/svg',exist_ok=True)
    for j in JUEGO:
        for k in A: open(f'{D}/svg/{j}-{k}.svg','w').write(svg(j,k));open(f'{D}/svg/{j}-{k}-chico.svg','w').write(svg(j,k,False))
    M=u(g.madre());G={j:{k:[u(svg(j,k)),u(svg(j,k,False))] for k in A} for j in JUEGO}
    open(D+'/propuesta.html','w').write(open(D+'/plantilla.html').read().replace('/*MADRE*/',M).replace('/*DATOS*/',f'const MA="{M}",G='+json.dumps(G)+';'))
