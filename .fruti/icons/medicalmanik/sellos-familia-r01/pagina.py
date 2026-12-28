# Arma propuesta.html. Uso: python3 gen.py && python3 pagina.py
import json,base64,gen as g
u=lambda s:'data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode();M=u(g.madre())
G={t:{k:[u(g.app(t,k)),u(g.app(t,k,False))] for k in g.fu.APP if k not in('administracion','prevent')} for t in('luz','liso')}
open(g.D+'/propuesta.html','w').write(open(g.D+'/plantilla.html').read().replace('/*MADRE*/',M).replace('/*DATOS*/',f'const MA="{M}",G='+json.dumps(G)+';'))
