# Médico y asistente en la pantalla Inicio. Uso: python3 avatar.py && python3 gen.py → inicio.html
import os,json,base64
D=os.path.dirname(os.path.abspath(__file__));u=lambda p,c=None:'data:image/svg+xml;base64,'+base64.b64encode((open(f'{D}/{p}').read().replace('currentColor',c) if c else open(f'{D}/{p}').read()).encode()).decode()
IMG={**{k:u(f'../inicio-demo-r01/svg/{k}.svg') for k in('medicalmanik',)},**{k:u(f'../final/svg/{k}.svg') for k in('agenda','impulsa','dental','prevent','suscripciones')},'agS':u('../final/svg/agenda-silueta.svg'),'eco':u('../final/svg/ecosistema.svg'),'logo':u('../final/svg/medicalmanik-logotipo.svg')}
AV={k:[u(f'../avatares-r01/svg/{k}{v}.svg') for v in('-mini','')] for k in('dra','dr','neutro')}
AV['equipo']=[u(f'svg/equipo{v}.svg') for v in('-mini','')]
h=open(D+'/plantilla.html').read().replace('/*DATOS*/','const IMG='+json.dumps(IMG)+',AV='+json.dumps(AV)+';');open(D+'/inicio.html','w').write(h);print('ok',len(h))
