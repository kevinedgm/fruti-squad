# Evaluación contra la norma · Nisa Nabani · r01. Uso: python3 gen.py → evaluacion.html (colores de ../sistema/project/tokens.json)
import json,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
T={t['name']:t['value'] for t in json.load(open('../sistema/project/tokens.json'))['color']['tokens']}
open('evaluacion.html','w').write(open('plantilla.html').read().replace('/*TOKENS*/',''.join(f'--{k}:{v};' for k,v in T.items())))
