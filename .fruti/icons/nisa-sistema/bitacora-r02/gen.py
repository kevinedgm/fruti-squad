# Formulario de bitácora · Nisa Nabani · r02. Uso: python3 gen.py → bitacora.html (colores de ../sistema/project/tokens.json)
import json,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
T={t['name']:t['value'] for t in json.load(open('../sistema/project/tokens.json'))['color']['tokens']}
import sys;sys.path.insert(0,'../cabeceras-r01');import cab
open('bitacora.html','w').write(open('plantilla.html').read().replace('/*TOKENS*/',''.join(f'--{k}:{v};' for k,v in T.items())).replace('/*CAB*/',cab.CSS).replace('/*GLIFO*/',cab.glifo('secciones-r01','bitacora-bebidas')))
