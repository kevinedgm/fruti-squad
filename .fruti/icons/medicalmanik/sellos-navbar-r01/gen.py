# Sellos en la barra superior de cada app · r01 (2026-12-28). Uso: python3 gen.py → navbar.html
import os, json, base64
D=os.path.dirname(os.path.abspath(__file__)); C=os.path.join(D,'../sellos-color-r01/svg'); F=os.path.join(D,'../sellos-i-r02/svg')
u=lambda s:'data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode(); rd=lambda p:open(p).read()
K=['expediente','agenda','compras','farmacia','impulsa','grupos','administracion']
IMG={str(n):{k:u(rd(f'{C}/{n}-{k}.svg') if n else rd(f'{F}/{k}.svg')) for k in K} for n in range(6)}
IMG['s']={k:u(rd(f'{F}/{k}-1tinta.svg').replace('currentColor','#234899')) for k in K}   # silueta sola, para tamaños chicos
ECO={'0':u(rd(F+'/ecosistema.svg')),'1':u(rd(D+'/../sellos-cuadro-luz-archivo/svg/ecosistema-1tinta.svg').replace('currentColor','#234899'))}
AV={k:[u(rd(f'{D}/../avatares-r01/svg/{k}{v}.svg')) for v in ('-mini','')] for k in ('dra','dr','neutro')}   # perfil sin foto: mini hasta 40 px, completo arriba
APPS=[('expediente','Expediente','Buscar paciente o folio',['Pacientes','Consultas','Recetas','Estudios']),('agenda','Agenda','Buscar cita o paciente',['Hoy','Semana','Pacientes','Médicos']),('compras','Compras','Buscar orden o proveedor',['Órdenes','Proveedores','Facturas','Pagos']),('farmacia','Farmacia','Buscar producto, receta o lote',['Recetas','Inventario','Lotes','Caducidades']),('impulsa','Impulsa','Buscar campaña',['Campañas','Promociones','Contactos','Resultados']),('grupos','Grupos','Buscar clínica o médico',['Clínicas','Médicos','Reportes','Accesos']),('administracion','Administración','Buscar cuenta',['Cuentas','Planes','Soporte','Accesos'])]
h=rd(D+'/plantilla.html').replace('/*DATOS*/','const IMG='+json.dumps(IMG)+',ECO='+json.dumps(ECO)+',AV='+json.dumps(AV)+',APPS='+json.dumps(APPS,ensure_ascii=False)+';')
open(D+'/navbar.html','w').write(h); print('ok',len(h))
