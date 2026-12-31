# Módulo de bitácoras · Nisa Nabani · r01. Uso: python3 gen.py → modulo.html (formularios de ../bitacora-r03)
import base64,os,importlib.util as iu
D=os.path.dirname(os.path.abspath(__file__));sp=iu.spec_from_file_location('bi',D+'/../bitacora-r03/gen.py');bi=iu.module_from_spec(sp);sp.loader.exec_module(bi)
ic='data:image/svg+xml;base64,'+base64.b64encode(open(D+'/../secciones-r01/svg/bitacora-bebidas.svg','rb').read()).decode()
open(D+'/modulo.html','w').write(bi.arma(open(D+'/plantilla.html').read()).replace('/*ICONO*/',ic))
