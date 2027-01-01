# Header de las ventanas · r03, A con menos densidad. Uso: python3 gen.py → cabeceras.html
import os,sys,json,base64
D=os.path.dirname(os.path.abspath(__file__));R=D+'/..';sys.dont_write_bytecode=True;sys.path.insert(0,R+'/cabeceras-r01')
from cab import glifo
b=lambda f:'data:image/svg+xml;base64,'+base64.b64encode(open(f,'rb').read()).decode()
I={'bita':'bitacora-bebidas','mues':'recepcion-aguas','canc':'recepcion-bebidas'}
G={k:{'img':b(f'{R}/secciones-r01/svg/{n}.svg'),'gl':glifo('secciones-r01',n,k=='canc','' if k=='bita' else ' al')} for k,n in I.items()}
h=open(D+'/plantilla.html').read().replace('/*NISA*/',open(R+'/estetica-r01/nisa.css').read()).replace('/*GLIFOS*/',json.dumps(G,ensure_ascii=False))
open(D+'/cabeceras.html','w').write(h)
