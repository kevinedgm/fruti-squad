# Cargas y ventanas · Nisa Nabani · r02. Uso: python3 gen.py <carpeta icons de lucide-static 1.96.0>
# Colores de ../sistema/project/tokens.json; íconos de línea de Lucide (ISC).
import re,sys,os,json
LU=os.path.abspath(sys.argv[1]);os.chdir(os.path.dirname(os.path.abspath(__file__)))
T={t['name']:t['value'] for t in json.load(open('../sistema/project/tokens.json'))['color']['tokens']}
def ic(m):
    s=re.sub(r'<!--.*?-->','',open(f'{LU}/{m[1]}.svg').read());d=''.join(l.strip() for l in s.split('>',1)[1].rsplit('</svg>',1)[0].splitlines())
    return f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
s=open('plantilla.html').read()
s=s.replace('/*TOKENS*/',''.join(f'--{k}:{v};' for k,v in T.items()))
s=re.sub(r'\{\{([a-z0-9-]+)\}\}',ic,s)
import importlib.util as iu
sp=iu.spec_from_file_location('es','../estatus-r01/gen.py');es=iu.module_from_spec(sp);D=os.getcwd();sp.loader.exec_module(es);os.chdir(D)
s=s.replace('/*ESTATUS*/',json.dumps({k:[v[1],v[2],v[3],es.svg(k,' class="i"')] for k,v in es.ST.items()},ensure_ascii=False))
import sys;sys.path.insert(0,'../cabeceras-r03');import cab
for k,v in {'nueva':('secciones-r01','recepcion-muestras'),'ver':('modulos-r01','muestras'),'hace':('secciones-r01','file-pen-line')}.items(): s=s.replace(f'/*GL-{k}*/',cab.placa(*v))
s=s.replace('/*SE-irreversible*/',open('../mensajes-r04/svg/irreversible.svg').read());s=s.replace('/*CAB*/',cab.CSS).replace('/*CAB-JS*/',cab.JS)
open('cargas-overlays.html','w').write(s)
