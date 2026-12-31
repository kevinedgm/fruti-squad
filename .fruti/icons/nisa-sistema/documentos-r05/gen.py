# Avance de documentos de la muestra · Nisa Nabani · r05. Uso: python3 gen.py
# Hoja = el documento existe (punteada: todavía no). Sobre = el correo: tacha no enviado, palomita enviado.
import os,json
os.chdir(os.path.dirname(os.path.abspath(__file__)))
HOJA='M19 2.500H7A3.500 3.500 0 0 0 3.500 6v26A3.500 3.500 0 0 0 7 35.500h18.500A3.500 3.500 0 0 0 29 32V12.500zM19 2.500v10h10'
def con_sobre(k,c,sobre,marca):
    return f'''<mask id="h-{k}" maskUnits="userSpaceOnUse" x="0" y="0" width="48" height="46"><path d="M0 0h48v46H0z" fill="#fff"/><rect x="17" y="21.500" width="31" height="24.500" rx="6" fill="#000"/></mask><path d="{HOJA}M10 18.500h9M10 25h4" stroke="{c}" mask="url(#h-{k})"/><rect x="19.500" y="24" width="27.500" height="19.500" rx="3.800" fill="{sobre}"/><path d="M20.500 25.800 33.250 32.800 46 25.800" stroke="#fff" stroke-width="1.700"/><path d="{marca}" stroke="#fff" stroke-width="2.700"/>'''
I={'sin-generar':'<g transform="translate(7 4.500)" stroke="#fff"><path d="M18 1H7.500A3.500 3.500 0 0 0 4 4.500v28A3.500 3.500 0 0 0 7.500 36h19a3.500 3.500 0 0 0 3.500-3.500V13z" stroke-dasharray="4.600 4.300"/><path d="M17 15v11M11.500 20.500h11"/></g>',
'no-enviado':con_sobre('no','#3D2A00','#B42318','m30.400 35 5.700 5.700m0-5.700-5.700 5.700'),
'enviado':con_sobre('si','#052A76','#1D4FB8','m28.800 37.700 3.200 3.100 5.900-5.900')}
if __name__=='__main__':
    A={k:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 46" fill="none" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{v}</svg>' for k,v in I.items()}
    # Archivos de entrega: con el fondo incluido, listos para usarse como imagen a 44 px
    FO={'sin-generar':'#B23A0E','no-enviado':'#FFE27A','enviado':''}
    for k,v in I.items():
        f=f'<rect width="58" height="58" rx="17" fill="{FO[k]}"/>' if FO[k] else ''
        open(f'svg/{k}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 58 58" fill="none" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{f}<g transform="translate(5 6)">{v}</g></svg>')
    import importlib.util as iu
    D=os.getcwd();sp=iu.spec_from_file_location('es','../estatus-r01/gen.py');es=iu.module_from_spec(sp);sp.loader.exec_module(es);os.chdir(D)
    E={k:[v[1],v[2],v[3],es.svg(k)] for k,v in es.ST.items()}
    open('documentos.html','w').write(open('plantilla.html').read().replace('/*DIBUJOS*/',json.dumps(A)).replace('/*ESTATUS*/',json.dumps(E,ensure_ascii=False)))
