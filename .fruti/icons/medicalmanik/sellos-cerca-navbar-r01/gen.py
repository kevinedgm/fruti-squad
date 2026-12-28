# Acercamiento en la barra · r01 (2026-12-28). Uso: python3 gen.py → navbar.html
import os,json,base64,importlib.util
D=os.path.dirname(os.path.abspath(__file__));sp=importlib.util.spec_from_file_location('co',D+'/../sellos-cerca-color-r01/gen.py');co=importlib.util.module_from_spec(sp);sp.loader.exec_module(co)
u=lambda s:'data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode();f=lambda r:u(open(f'{D}/../{r}').read())
AV={'dra':f('avatares-r01/svg/dra-mini.svg'),'dr':f('avatares-r01/svg/dr-mini.svg'),'neutro':f('avatares-r01/svg/neutro-mini.svg'),'equipo':f('inicio-demo-r03/svg/equipo-mini.svg')}
G={n:{k:u(co.svg(n,k)) for k in co.F} for n in co.COL}
open(D+'/navbar.html','w').write(open(D+'/plantilla.html').read().replace('/*DATOS*/',f'const MA="{u(co.g.madre())}",AV={json.dumps(AV)},C={json.dumps({n:v[0] for n,v in co.COL.items()},ensure_ascii=False)},G={json.dumps(G)};'))
