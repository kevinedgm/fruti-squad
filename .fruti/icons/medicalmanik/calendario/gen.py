# Agenda semanal de Expediente · Uso: python3 gen.py → agenda.html. Iconos de ../citas-final, sello de ../final.
import json, re
E = json.load(open('../citas-final/estados.json')); S = json.load(open('sellos.json'))
for k in E: E[k]['svg'] = re.search(r'd="([^"]+)"', open(f'../citas-final/svg/{k}.svg').read())[1]
S['expediente'] = open('../final/svg/expediente.svg').read()
s = open('plantilla.html').read().replace('/*DATA*/', f'const SELLO={json.dumps(S, ensure_ascii=False)},EST={json.dumps(E, ensure_ascii=False)};')
open('agenda.html', 'w').write(s); print('ok')
