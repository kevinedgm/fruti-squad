# Color sobre los sellos de ../m-objeto-r01 (2026-12-29). Las formas no cambian. Uso: python3 gen.py → svg/ y propuesta.html
import os,json,base64,re,importlib.util
D=os.path.dirname(os.path.abspath(__file__));s=importlib.util.spec_from_file_location('o',os.path.join(D,'../m-objeto-r01/gen.py'));o=importlib.util.module_from_spec(s);s.loader.exec_module(o);os.chdir(D)
AZ,CI,BL='#234899','#4DC5D5','#F8FAFD';F=['expediente','agenda','compras','farmacia','impulsa','administracion']
# clave: (nombre, frase, cuadro, M, piezas); None = degradado
V={'azul':('Azul sólido','Un solo azul en todo y la M en blanco.',AZ,BL,AZ),
'emecian':('Azul con M cian','El mismo azul, y la M toma el cian del logotipo.',AZ,CI,AZ),
'cian':('Cuadro cian','El cuadro en cian, con la M y las piezas en azul.',CI,AZ,AZ),
'claro':('Cuadro claro','Un cian muy suave de fondo, con la M y las piezas en azul.','#D3F0F4',AZ,AZ),
'continuo':('Degradado continuo','Una sola luz recorre el objeto completo, piezas incluidas.','G',BL,'G'),
'actual':('Como estaba','El cuadro con el degradado del logotipo y las piezas en azul.',None,BL,AZ)}
def pinta(k,v):
    _,_,cu,eme,pz=V[v];t=o.svg(k)
    if cu=='G':
        c=o.svg(k,'chico');d,b=re.search(r'<defs>(.*)</defs>(.*)</svg>',c,re.S).groups();b=b.replace(AZ,'#fff').replace(f'url(#g-{k}chico)','#fff')
        m=re.search(r'<g transform="[^"]*">(?=<path d="[^"]*" fill="url\(#g-)',t)[0]+re.search(r'<path clip-path.*?/>',t)[0]+'</g>';cl=re.search(r'<clipPath id="c-.*?</clipPath>',t)[0]
        return t[:t.index('<defs>')]+f'<defs>{d}{cl}<linearGradient id="z" gradientUnits="userSpaceOnUse" x1="12" y1="88" x2="88" y2="12"><stop offset="0" stop-color="#1C489B"/><stop offset=".4" stop-color="#1C489B"/><stop offset="1" stop-color="#2F8BC0"/></linearGradient><mask id="zz">{b}</mask></defs><rect width="100" height="100" fill="url(#z)" mask="url(#zz)"/>{m}</svg>'
    t=t.replace(f'fill="{BL}"',f'fill="{eme}"');return t if cu is None else t.replace(f'url(#g-{k})',cu)
if __name__=='__main__':
    assert o.BL.upper()==BL,o.BL
    os.makedirs('svg',exist_ok=True);G={'logo':open('../final/svg/medicalmanik-logotipo.svg').read()}
    for v in V:
        for k in F: G[f'{v}-{k}']=pinta(k,v);open(f'svg/{v}-{k}.svg','w').write(G[f'{v}-{k}'])
    f=lambda c:c/12.92 if c<=.04045 else((c+.055)/1.055)**2.4;L=lambda h:sum(w*f(int(h[i:i+2],16)/255) for w,i in zip((.2126,.7152,.0722),(1,3,5)));C=lambda a,b:round((max(L(a),L(b))+.05)/(min(L(a),L(b))+.05),2)
    for a,b in((AZ,'#FFFFFF'),(BL,AZ),(CI,AZ),(AZ,'#D3F0F4'),('#2F8BC0','#FFFFFF'),(BL,'#2F8BC0'),(BL,CI)): print(a,b,C(a,b))
    open('propuesta.html','w').write(open('plantilla.html').read().replace('/*DATOS*/','const V='+json.dumps({k:v[:2] for k,v in V.items()},ensure_ascii=False)+',G='+json.dumps({k:'data:image/svg+xml;base64,'+base64.b64encode(x.encode()).decode() for k,x in G.items()})+';'))
