# Barra que muestra la casa, r02 (2026-12-29). Compras usa ../compras-r02/svg/a.svg, provisional hasta que se elija. Uso: python3 gen.py → barra.html
import os,json,base64
D=os.path.dirname(os.path.abspath(__file__));u=lambda r:'data:image/svg+xml;base64,'+base64.b64encode(open(f'{D}/../{r}','rb').read()).decode()
AV={'dra':u('avatares-r01/svg/dra-mini.svg'),'dr':u('avatares-r01/svg/dr-mini.svg'),'neutro':u('avatares-r01/svg/neutro-mini.svg'),'equipo':u('inicio-demo-r03/svg/equipo-mini.svg')}
G={'final':{k:u(f'final/svg/{k}.svg') for k in('expediente','agenda','compras','farmacia','impulsa','grupos','dental')}};G['final']['compras']=u('compras-r02/svg/a.svg')
open(D+'/barra.html','w').write(open(D+'/plantilla.html').read().replace('/*DATOS*/',f'const LO="{u("final/svg/medicalmanik-logotipo.svg")}",MA="{u("final/svg/medicalmanik.svg")}",AV={json.dumps(AV)},G={json.dumps(G)};'))
