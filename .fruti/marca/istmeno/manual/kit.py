# Arma el paquete de uso en final/: iconos, dibujos, icono de la app, tokens en JSON y componentes. Todo sale de la fuente real.
import sys,os,re,json,shutil; sys.dont_write_bytecode=True
A=os.path.dirname(os.path.abspath(__file__)); M=A+'/..'; C=M+'/app/componentes'; F=M+'/final'
sys.path[:0]=[C+'/iconos',C+'/dibujos',M+'/app/logo/l01']
from iconos import D; import dibujos; from logo import simbolo,camino
T=open(F+'/istmeno-tokens.css').read(); V=dict(re.findall(r'--(ist-[a-z0-9-]+):([^;]+);',T.split('@media')[0]))
def val(v):
    while (m:=re.fullmatch(r'var\(--([^)]+)\)',v)): v=V[m.group(1)]
    return v
hexa=lambda s:re.sub(r'var\(--([^),]+)\)',lambda m:val(V[m.group(1)]),s)
N='xmlns="http://www.w3.org/2000/svg" '
if __name__=='__main__':
    for k,d in D.items(): open(f'{F}/iconos/{k}.svg','w').write(f'<svg {N}viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>\n')
    for n,f in(('dia-cumplido',dibujos.dia_cumplido),('cuenco-vacio',dibujos.cuenco_vacio)): open(f'{F}/dibujos/{n}.svg','w').write(hexa(f()).replace('<svg class="dibujo" ','<svg '+N)+'\n')
    def app(lado,alto,r,tipo='jicara'):   # símbolo centrado sobre grafito
        g=simbolo(alto,tipo=tipo); b=g.bounds; g=simbolo(alto,(lado-(b[2]-b[0]))/2,(lado-alto)/2,tipo)
        return f'<svg {N}viewBox="0 0 {lado} {lado}"><rect width="{lado}" height="{lado}" rx="{r}" fill="{val(V["ist-s-marca"])}"/><path fill="{val(V["ist-a-marca"])}" d="{camino(g.simplify(.05))}"/></svg>\n'
    open(F+'/icono-app/icono.svg','w').write(app(512,250,0)); open(F+'/icono-app/icono-redondeado.svg','w').write(app(512,250,112)); open(F+'/icono-app/favicon.svg','w').write(app(512,330,96,'jicara-pequena'))
    G={};
    for k,v in V.items():
        g=k[4:]; fam=re.match(r'(grafito|cobre|error|aviso|info)-\d+$',g)
        grupo='escala' if fam else {'s':'superficie','a':'acento','t':'texto-linea-foco','letra':'letra','esp':'espacio','mov':'movimiento','sombra':'sombra','radio':'forma','objetivo':'forma','alto':'forma','fuente':'letra','peso':'letra','cifras':'letra'}.get(g.split('-')[0],'accion' if 'accion' in g else 'estado')
        G.setdefault(grupo,{})[k]={'valor':v,**({'resuelto':val(v)} if v.startswith('var(') else {})}
    json.dump({'nombre':'ISTMEÑO','tema':'claro','generado_de':'final/istmeno-tokens.css','tokens':G},open(F+'/istmeno-tokens.json','w'),ensure_ascii=False,indent=1)
    P=['base.css','armazon/armazon.css','pagina/pagina.css','cargador/cargador.css','marca/marca.css']
    for p in P+['cargador/cargador.js']: shutil.copy(f'{C}/{p}',F+'/componentes/'+os.path.basename(p))
    open(F+'/LEEME.md','w').write('''# ISTMEÑO · paquete de uso

Generado por `manual/kit.py`; no se edita a mano.

| Qué necesitas | Archivo |
|---|---|
| Logo sobre grafito | `logo-horizontal-sobre-oscuro.svg`, `logo-vertical-sobre-oscuro.svg` |
| Logo sobre blanco | `logo-horizontal-sobre-claro.svg`, `logo-vertical-sobre-claro.svg` |
| Símbolo solo | `isotipo.svg`; a 24 px o menos, `isotipo-pequeno.svg` |
| Símbolo animado | `jicara-entrada.svg` (una vez), `jicara-cargando.svg` (en bucle) |
| Icono de la app | `icono-app/` |
| Iconos y dibujos | `iconos/`, `dibujos/` |
| Colores, letra, medidas | `istmeno-tokens.css`, `istmeno-tokens.json` |
| Componentes | `componentes/`: carga primero los tokens y luego `base.css` |

`marca.css` es solo para Entrada y PIN. `armazon.css` y `pagina.css` son para las pantallas de trabajo: no se cargan juntas con `marca.css`.

La letra es Archivo (licencia OFL). No viene en el paquete: hay que instalarla o alojarla.
''')
    print(len(V),'tokens',len(D),'iconos')
