# Íconos de línea para el menú de Nisa Nabani · r01 (2026-12-31). Uso: python3 gen.py [carpeta icons de lucide-static 1.96.0]
# Sin la carpeta, los de Lucide se leen de svg/ (ya guardados). Genera svg/, sprite.svg, menu.json y menu.html.
import os,re,sys,json
D=os.path.dirname(os.path.abspath(__file__));os.chdir(D);LU=sys.argv[1] if len(sys.argv)>1 else None
sys.path.insert(0,'../registros-r01');import importlib.util as iu
sp=iu.spec_from_file_location('reg','../registros-r01/gen.py');reg=iu.module_from_spec(sp);sp.loader.exec_module(reg);os.chdir(D)
LIB=['M2 7h4','M2 12h4','M2 17h4','M8 22H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h11a2 2 0 0 1 2 2v3.5']   # libreta: bitácora
TAB=['M8 2h6a1 1 0 0 1 1 1v2a1 1 0 0 1-1 1H8a1 1 0 0 1-1-1V3a1 1 0 0 1 1-1z','M15 4h2a2 2 0 0 1 2 2v1.5','M8 22H5a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2']   # tabla: ficha
CHA=['M3 15v5a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-5']   # charola: recepción
GOTA=['M16.500 22a4.500 4.500 0 0 0 4.500-4.500c0-2.400-2.600-3.600-4.500-6.500-1.900 2.900-4.500 4.100-4.500 6.500a4.500 4.500 0 0 0 4.500 4.500']
MANZ=['M16.5 14.6c-1-.7-4.5-1-4.500 2.700 0 2.600 1.600 4.700 3 4.700.6 0 1-.3 1.500-.3s.9.3 1.500.3c1.400 0 3-2.100 3-4.700 0-3.700-3.500-3.400-4.500-2.700','M16.500 14.600c0-1.500.6-2.600 1.700-3.400']
BROT=['M16.500 22v-5','M16.500 18c0-2.500-1.700-4-5-4 0 2.700 1.800 4 5 4','M16.500 16c0-2.600 1.700-4.200 5-4.200 0 2.800-1.800 4.200-5 4.200','M13 22h7']
VASO=['M12.500 12h8l-.7 8.600a1.500 1.500 0 0 1-1.500 1.400h-3.600a1.500 1.500 0 0 1-1.500-1.400z','M13 16.500h7']
PROPIOS={
'aguas-alimentos':['M7 13a4.500 4.500 0 0 0 4.500-4.500C11.500 6.100 8.900 4.900 7 2 5.100 4.900 2.500 6.100 2.500 8.500A4.500 4.500 0 0 0 7 13']+MANZ,
'muestras-hoy':['M2 2h7','M3 2v17a2.500 2.500 0 0 0 5 0V2','M3 12h5','M22 15a5 5 0 1 1-10 0 5 5 0 0 1 10 0','M17 12.800V15l1.500 1.200'],
'recepcion-muestras':CHA+['M8.500 2h7','M10 2v13a2 2 0 0 0 4 0V2','M10 9h4'],
'recepcion-bebidas':CHA+['M10.500 2h3v3.500L15 8v8a1 1 0 0 1-1 1h-4a1 1 0 0 1-1-1V8l1.500-2.500z','M9 12h6'],
'recepcion-aguas':CHA+['M12 16a5 5 0 0 0 5-5c0-2.700-2.900-4.300-5-8-2.100 3.700-5 5.300-5 8a5 5 0 0 0 5 5'],
'bitacora-aguas':LIB+GOTA,'bitacora-alimentos':LIB+MANZ,'bitacora-suelos':LIB+BROT,'bitacora-bebidas':LIB+VASO,
'ficha-aguas':TAB+GOTA,'ficha-alimentos':TAB+MANZ,
'sistema-gestion':['M3 12a9 9 0 0 1 9-9 9.75 9.75 0 0 1 6.74 2.74L21 8','M21 3v5h-5','M21 12a9 9 0 0 1-9 9 9.75 9.75 0 0 1-6.74-2.74L3 16','M8 16H3v5','m9 12 2 2 4-4'],
'agave':['M12 21c-2.500-5-2.500-13 0-18 2.500 5 2.500 13 0 18','M12 21C8.500 18.500 6 14 5.500 7.500','M12 21c3.500-2.500 6-7 6.500-13.500','M12 21c-4 0-7.500-2-10-6.500','M12 21c4 0 7.500-2 10-6.500'],
'resultados-agave':['M3 3v16a2 2 0 0 0 2 2h16','M14 17c-2-4-2-9.500 0-13.500 2 4 2 9.500 0 13.500','M14 17c-3-1-5-3.500-6-7.500','M14 17c3-1 5-3.500 6-7.500'],
'agenda-avisos':['M8 2v4','M16 2v4','M3 10h9','M9 22H5a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v2.500','M12.500 19.200h9c-1-.9-1.300-1.800-1.300-3.600a3.200 3.200 0 0 0-6.400 0c0 1.800-.3 2.700-1.300 3.600','M17 22v.01'],
'registros-calidad':reg.LINEA['calidad']}
PROPIOS={k:[re.sub(r'(\.\d*?[1-9])0+(?=\D|$)',r'\1',d) for d in v] for k,v in PROPIOS.items()}
P='*'  # icono propio
MENU=[(11,'Muestras e informes','test-tube',[('3-7','Muestras de hoy','muestras-hoy'),('3-10','Informes y documentos','file-check')]),
(3,'Bebidas alcohólicas','bottle-wine',[('3-9','Recepción de muestras','recepcion-muestras'),('3-11','Bitácoras','bitacora-bebidas'),('3-2','Ficha de análisis','clipboard-list'),('3-3','Revisión y enmiendas','file-pen-line')]),
(6,'Aguas y alimentos','aguas-alimentos',[('6-2','Recepción de muestras','recepcion-muestras'),('6-3','Bitácoras de aguas','bitacora-aguas'),('6-4','Ficha de aguas','ficha-aguas'),('6-6','Bitácoras de alimentos','bitacora-alimentos'),('6-5','Ficha de alimentos','ficha-alimentos'),('6-7','Bitácoras de suelos','bitacora-suelos')]),
(14,'Calidad','badge-check',[('14-1','Registros de calidad','registros-calidad'),('14-2','Disoluciones','beaker'),('11-18','Hojas de seguridad','file-exclamation-point'),('1-3','Sistema de gestión','sistema-gestion'),('11-15','Control de cambios','file-diff')]),
(2,'Clientes','building-2',[('2-1','Registro de clientes','contact'),('10-1','Cotizaciones','receipt-text'),('8-1','Cupones','ticket-percent'),('5-2','Accesos al panel','key-round')]),
(10,'Cobranza','hand-coins',[('11-12','Órdenes por cobrar','clipboard-clock'),('5-1','Aprobación de pagos','banknote-check'),('2-4','Bolsa electrónica y pagos','wallet'),('2-3','Estados de cuenta','file-spreadsheet')]),
(9,'Compras e inventario','shopping-cart',[('9-6','Gestión de compras','shopping-bag'),('9-4','Inventario','boxes'),('9-2','Productos','package')]),
(4,'Reportes','chart-column',[('4-3','Indicadores del laboratorio','gauge'),('4-2','Estadísticas de muestras','chart-pie'),('4-4','Análisis por parámetro','chart-scatter'),('4-5','Resultados por agave','resultados-agave'),('4-1','Ingresos','circle-dollar-sign')]),
(12,'Catálogos','library',[('1-4','Servicios y precios','tags'),('12-1','Normas','scroll-text'),('12-2','Referencias de informes','bookmark'),('12-4','Agaves','agave'),('12-5','Clases','barrel'),('12-6','Categorías','layers'),('12-3','Proveedores','truck')]),
(1,'Administración','settings',[('1-6','Usuarios','users'),('1-5','Agenda y avisos','agenda-avisos')]),
(13,'Versiones anteriores','history',[('3-1','Recepción de bebidas','recepcion-bebidas'),('3-4','Bitácoras de bebidas','bitacora-bebidas'),('11-17','Bitácoras (intermedia)','notebook-pen'),('13-2','Recepción de aguas','recepcion-aguas'),('3-6','Informes y documentos','file-check'),('2-2','Clientes','building-2'),('13-1','Inventario','boxes'),('13-3','Catálogo de servicios','tags'),('1-2','Control de cambios','file-diff')])]
AT='xmlns="http://www.w3.org/2000/svg" {}viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
def cuerpo(k):
    if k in PROPIOS: return ''.join(f'<path d="{d}"/>' for d in PROPIOS[k])
    f=f'{LU}/{k}.svg' if LU else f'svg/{k}.svg'
    return ''.join(re.findall(r'<(?:path|circle|rect|line|ellipse|polyline|polygon)[^>]*>',open(f).read())).replace(' />','/>')
if __name__=='__main__':
    US=[];[US.append(i) for m in MENU for i in [m[2]]+[s[2] for s in m[3]] if i not in US]
    C={k:cuerpo(k) for k in US}
    for k in US: open(f'svg/{k}.svg','w').write(f'<svg {AT.format("width=%s height=%s "%(chr(34)+"24"+chr(34),chr(34)+"24"+chr(34)))} focusable="false" aria-hidden="true">{C[k]}</svg>')
    open('sprite.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg">'+''.join(f'<symbol id="nn-{k}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{C[k]}</symbol>' for k in US)+'</svg>')
    J=[{'modulo':m,'nombre':n,'icono':i,'secciones':[{'seccion':a,'nombre':b,'icono':c} for a,b,c in s]} for m,n,i,s in MENU]
    json.dump({'origen':{k:'propio' if k in PROPIOS else 'lucide' for k in US},'menu':J},open('menu.json','w'),ensure_ascii=False,indent=1)
    for m in J:
        q=[s['icono'] for s in m['secciones']];assert len(q)==len(set(q)),m['nombre']
    print(len(J),'módulos',sum(len(m['secciones']) for m in J),'secciones',len(US),'dibujos',sum(k in PROPIOS for k in US),'propios')
    if os.path.exists('plantilla.html'): open('menu.html','w').write(open('plantilla.html').read().replace('/*DATOS*/',f'const C={json.dumps(C)},M={json.dumps(J,ensure_ascii=False)};'))
