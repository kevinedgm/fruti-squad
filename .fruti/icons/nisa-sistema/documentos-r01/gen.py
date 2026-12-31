# Documentos de la muestra (informe, enmienda, traducción) · Nisa Nabani · r01. Uso: python3 gen.py
import os,json
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# dibujos en caja de 24; el de traducción es «languages» de Lucide (ISC)
G={'informe':'<path d="M13.500 2.500H7a2 2 0 0 0-2 2v15a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8zM13.500 2.500V8H19M8.500 12.500h7M8.500 16.500h4.500"/>',
'enmienda':'<path d="M19 9V8l-5.500-5.500H7a2 2 0 0 0-2 2v15a2 2 0 0 0 2 2h2.500M13.500 2.500V8H19"/><path d="M19.300 12.300a1.700 1.700 0 0 1 2.400 2.400l-6.200 6.200-3.200.8.800-3.200z"/>',
'traduccion':'<path d="m5 8 6 6M4 14l6-6 2-3M2 5h12M7 2h1M22 22l-5-10-5 10M14 18h6"/>'}
# estado: nombre, dibujo, fondo, borde, seña
ES={'por-generar':('Por generar','#535B70','#FFFFFF','dash',''),
'por-enviar':('Por enviar','#2E1F00','#FFC93C','','flecha'),
'enviado':('Enviado','#1E5A22','#E3F1E4','','check'),
'sustituido':('Sustituido','#535B70','#E9ECF3','','pasa'),
'por-revisar':('Por revisar','#6B4B00','#FFFFFF','linea','alerta')}
VALE={'informe':['por-generar','por-enviar','enviado','sustituido'],'enmienda':['por-generar','por-enviar','enviado'],'traduccion':['por-generar','por-enviar','enviado','por-revisar']}
def svg(d,e):
    _,c,f,b,s=ES[e];o=f'<rect x="1" y="1" width="34" height="34" rx="10" fill="{f}"'
    o+=' stroke="#858DA3" stroke-width="1.600" stroke-dasharray="4 3.200"' if b=='dash' else ' stroke="#8A6100" stroke-width="1.600"' if b else ''
    o+=f'/><g transform="translate(7.500 7) scale(.875)" fill="none" stroke="{c}" stroke-width="2.100" stroke-linecap="round" stroke-linejoin="round">{G[d]}</g>'
    if s:
        cc={'check':'#2E7D32','flecha':'#052A76','alerta':'#8A6100','pasa':'#535B70'}[s];p={'check':'m29.200 32.200 2 2 3.700-4.100','flecha':'M32 35v-6m-2.600 2.500L32 28.900l2.600 2.600','alerta':'M32 28.800v3.400m0 2.500v.05','pasa':'M29 32h6m-2.500-2.600L35.100 32l-2.600 2.600'}[s]
        o+=f'<circle cx="32" cy="32" r="7.500" fill="{cc}" stroke="#fff" stroke-width="2"/><path d="{p}" fill="none" stroke="#fff" stroke-width="1.900" stroke-linecap="round" stroke-linejoin="round"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" aria-hidden="true">{o}</svg>'
if __name__=='__main__':
    A={}
    for d,l in VALE.items():
        for e in l: A[d+'/'+e]=svg(d,e);open(f'svg/{d}-{e}.svg','w').write(A[d+'/'+e])
    for d,g in G.items():
        A[d]=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{g}</svg>';open(f'svg/{d}.svg','w').write(A[d])
    open('documentos.html','w').write(open('plantilla.html').read().replace('/*DIBUJOS*/',json.dumps(A)))
