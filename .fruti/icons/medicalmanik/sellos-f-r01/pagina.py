# Arma propuesta.html. Uso: python3 gen.py && python3 pagina.py
import json,base64,gen as g
u=lambda s:'data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode()
G={m:{n:{k:[u(g.svg(m,k,v)),u(g.svg(m,k,v,True))] for k in g.APP} for n,v in(('azul',False),('propio',True))} for m in 'acb'}
open(g.D+'/propuesta.html','w').write(open(g.D+'/plantilla.html').read().replace('/*DATOS*/','const G='+json.dumps(G)+';'));print('ok')
