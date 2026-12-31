# Avance de documentos de la muestra · Nisa Nabani · r04. Uso: python3 gen.py
# El ícono dice el estado; el título de la columna dice el documento.
import os,json
os.chdir(os.path.dirname(os.path.abspath(__file__)))
I={'sin-generar':'<path d="M13.500 2.500H7a2 2 0 0 0-2 2v15a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z" stroke-dasharray="3.200 3.100"/><path d="M12 10.500v6M9 13.500h6"/>',
'no-enviado':'<path d="M21.500 9.500V7a2 2 0 0 0-2-2h-15a2 2 0 0 0-2 2v10a2 2 0 0 0 2 2H14M3 7.500l9 6 5-3.300M20 13v4.500M20 21v.050"/>',
'enviado':'<path d="M21.500 11V7a2 2 0 0 0-2-2h-15a2 2 0 0 0-2 2v10a2 2 0 0 0 2 2H11M3 7.500l9 6 9-6M14.500 18.500l2.500 2.500 5-5.500"/>'}
if __name__=='__main__':
    A={k:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{v}</svg>' for k,v in I.items()}
    for k,v in A.items(): open(f'svg/{k}.svg','w').write(v)
    import importlib.util as iu
    D=os.getcwd();sp=iu.spec_from_file_location('es','../estatus-r01/gen.py');es=iu.module_from_spec(sp);sp.loader.exec_module(es);os.chdir(D)
    E={k:[v[1],v[2],v[3],es.svg(k)] for k,v in es.ST.items()}
    open('documentos.html','w').write(open('plantilla.html').read().replace('/*DIBUJOS*/',json.dumps(A)).replace('/*ESTATUS*/',json.dumps(E,ensure_ascii=False)))
