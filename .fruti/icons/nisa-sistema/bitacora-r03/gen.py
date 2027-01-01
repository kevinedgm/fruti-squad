# Formulario de bitácora · Nisa Nabani · r03. Uso: python3 gen.py → bitacora.html. arma() también lo usa ../modulo-bitacoras-r01
import json,os,sys
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D+'/../cabeceras-r03');import cab
def arma(s):
    T=''.join(f"--{t['name']}:{t['value']};" for t in json.load(open(D+'/../sistema/project/tokens.json'))['color']['tokens'])
    r=lambda f:open(f'{D}/{f}').read()
    return s.replace('/*TOKENS*/',T).replace('/*FORM-CSS*/',r('form.css').replace('/*CAB*/',cab.CSS)).replace('/*FORM-JS*/',r('form.js').replace('/*CAB-JS*/',cab.JS).replace('/*GLIFO*/',cab.placa('secciones-r01','bitacora-bebidas')))
if __name__=='__main__': open(D+'/bitacora.html','w').write(arma(open(D+'/plantilla.html').read()))
