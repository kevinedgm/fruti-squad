# Sellos por función · r01 (2026-12-28): Agenda y Compras según lo que hacen. Uso: python3 gen.py → svg/ y propuesta.html
import os,json,base64,importlib.util
D=os.path.dirname(os.path.abspath(__file__));sp=importlib.util.spec_from_file_location('fa',D+'/../sellos-familia-r01/gen.py');g=importlib.util.module_from_spec(sp);sp.loader.exec_module(g);fu=g.fu
W='#F8FAFD';TK=fu.APP['compras'][0];ARG=fu.APP['agenda'][1];BOLSA='M22 0 H78 A15 15 0 0 1 92.9 13.2 L98.9 80 A18 18 0 0 1 81 100 H19 A18 18 0 0 1 1.1 80 L7.1 13.2 A15 15 0 0 1 22 0 Z'
P=lambda d:f'<path d="{d}" fill="{W}" fill-rule="evenodd"/>'
L=lambda d,w,c=W:f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
R=lambda x,y,o=1:f'<rect x="{x}" y="{y}" width="17" height="17" rx="4.5" fill="{W}" fill-opacity="{o}"/>'
CAMPANA='M50 23 C36 23 28.5 33 28.5 47 C28.5 57 25.5 61 21 65.5 C18.5 68 19.5 71.5 23 71.5 H77 C80.5 71.5 81.5 68 79 65.5 C74.5 61 71.5 57 71.5 47 C71.5 33 64 23 50 23 Z M39 78 H61 C60 84.5 56 88 50 88 C44 88 40 84.5 39 78 Z'
CUBO=''.join(f'<path d="{d}" fill="{W}" stroke="{W}" stroke-width="4" stroke-linejoin="round"/>' for d in('M50 20 L74 32 L50 44 L26 32 Z','M23 40 L45.5 51.3 V78 L23 66.7 Z','M77 40 L54.5 51.3 V78 L77 66.7 Z'))
RECIBO='M36 24 H64 A6 6 0 0 1 70 30 V82 L63.3 76 L56.6 82 L50 76 L43.4 82 L36.7 76 L30 82 V30 A6 6 0 0 1 36 24 Z M39.5 35 H60.5 A3 3 0 0 1 60.5 42 H39.5 A3 3 0 0 1 39.5 35 Z M39.5 50 H52.5 A3 3 0 0 1 52.5 57 H39.5 A3 3 0 0 1 39.5 50 Z'
CP=fu.APP['expediente'][0]
ESTETO=L('M36 23 H31 V40 A14 14 0 0 0 59 40 V23 H54 M45 54 V65 A13.5 13.5 0 0 0 72 65 V60',8)+f'<circle cx="72" cy="49" r="7.5" fill="none" stroke="{W}" stroke-width="7"/>'
PAC=f'<circle cx="36" cy="38" r="12" fill="{W}"/>'+P('M36 55 C24 55 16 63 16 75 C16 78 18 80 21 80 H51 C54 80 56 78 56 75 C56 63 48 55 36 55 Z')+L('M63 38 H80 M67 55 H80',8)
CAP=P(fu.INT['farmacia']);FRASCO='M20 10 H80 A18 18 0 0 1 98 28 V80 A20 20 0 0 1 78 100 H22 A20 20 0 0 1 2 80 V28 A18 18 0 0 1 20 10 Z'
TAPA=('solido','M20 -14 H80 A5 5 0 0 1 85 -9 V-3 A5 5 0 0 1 80 2 H20 A5 5 0 0 1 15 -3 V-9 A5 5 0 0 1 20 -14 Z')
HOJA='M21 0 H68 L100 32 V79 A21 21 0 0 1 79 100 H21 A21 21 0 0 1 0 79 V21 A21 21 0 0 1 21 0 Z';DOBLEZ=('solido','M75 -5 L105 25 H83 A8 8 0 0 1 75 17 Z')
LOCAL='M6 14 H94 V80 A20 20 0 0 1 74 100 H26 A20 20 0 0 1 6 80 Z';TOLDO=('solido','M16 -14 H84 L102 13 A13 13 0 0 1 76 13 A13 13 0 0 1 50 13 A13 13 0 0 1 24 13 A13 13 0 0 1 -2 13 Z')
RX=L('M32 76 V32 H46 A12 12 0 0 1 46 56 H32 M46 56 L71 84 M71 59 L48 84',9)
GLOBO='M21 0 H79 A21 21 0 0 1 100 21 V65 A21 21 0 0 1 79 86 H49 L27 104 A4 4 0 0 1 20 101 V86 A21 21 0 0 1 0 65 V21 A21 21 0 0 1 21 0 Z'
rd=lambda d:f'<path d="{d}" fill="{W}" stroke="{W}" stroke-width="6" stroke-linejoin="round"/>'
MEGA=rd('M66 20 V62 L43 53 H27 A6 6 0 0 1 21 47 V35 A6 6 0 0 1 27 29 H43 Z')+rd('M31 63 H40 L43 72 H34 Z')+L('M79 32 A11 11 0 0 1 79 50',7)
ETIQ='M38 -8 H62 A12 12 0 0 1 70.5 -4.5 L93 18 A17 17 0 0 1 98 30 V80 A20 20 0 0 1 78 100 H22 A20 20 0 0 1 2 80 V30 A17 17 0 0 1 7 18 L29.5 -4.5 A12 12 0 0 1 38 -8 Z'
PORC=f'<circle cx="50" cy="13" r="7.5" fill="{W}"/>'+L('M35 82 L65 40',9)+''.join(f'<circle cx="{x}" cy="{y}" r="7.5" fill="none" stroke="{W}" stroke-width="7"/>' for x,y in((32,48),(68,74)))
NUEVO=f'<circle cx="40" cy="28" r="12" fill="{W}"/>'+P('M40 45 C27 45 19 53 19 65 C19 69 21 71 24 71 H56 C59 71 61 69 61 65 C61 53 53 45 40 45 Z')+L('M76 32 V52 M66 42 H86',8)
EDIF='M34 -15 H66 A12 12 0 0 1 78 -3 V18 H84 A16 16 0 0 1 100 34 V84 A16 16 0 0 1 84 100 H16 A16 16 0 0 1 0 84 V34 A16 16 0 0 1 16 18 H22 V-3 A12 12 0 0 1 34 -15 Z'
GENTE=P(fu.INT['grupos']);VENT=''.join(f'<rect x="{x}" y="{y}" width="13" height="13" rx="4" fill="{W}"/>' for x in(32,55) for y in(2,))
ORG=L('M50 34 V50 M22 64 V56 A6 6 0 0 1 28 50 H72 A6 6 0 0 1 78 56 V64 M50 50 V64',6)+f'<circle cx="50" cy="28" r="12.5" fill="{W}"/>'+''.join(f'<rect x="{x}" y="62" width="19" height="19" rx="5.5" fill="{W}"/>' for x in(12.5,40.5,68.5))
GAF='M22 6 H78 A18 18 0 0 1 96 24 V82 A18 18 0 0 1 78 100 H22 A18 18 0 0 1 4 82 V24 A18 18 0 0 1 22 6 Z';CLIP=('solido','M42 -15 H58 A6 6 0 0 1 64 -9 V9 A5 5 0 0 1 59 14 H41 A5 5 0 0 1 36 9 V-9 A6 6 0 0 1 42 -15 Z')
MED=f'<circle cx="50" cy="40" r="12.5" fill="{W}"/>'+P('M50 57 C36 57 27 65 27 78 C27 82 29 84 32 84 H68 C71 84 73 82 73 78 C73 65 64 57 50 57 Z')+L('M43 59 L50 70 L57 59',5,'#2467AE')
X={'grupos':{'actual':(fu.CU,'tarjeta',GENTE),'edificio':(EDIF,None,VENT+f'<g transform="translate(1 17) scale(.97)">{GENTE}</g>'),'organigrama':(fu.CU,None,ORG),'gafete':(GAF,CLIP,MED)},
 'impulsa':{'actual':(fu.CU,fu.APP['impulsa'][1],P(fu.INT['impulsa'])),'megafono':(GLOBO,None,MEGA),'paciente':(GLOBO,None,NUEVO),'promocion':(ETIQ,None,PORC)},
 'farmacia':{'actual':(fu.CU,fu.APP['farmacia'][1],CAP),'frasco':(FRASCO,TAPA,RX),'receta':(HOJA,DOBLEZ,f'<g transform="translate(-3 6)">{CAP}</g>'),'local':(LOCAL,TOLDO,f'<g transform="translate(9 21) scale(.82)">{CAP}</g>')},
 'expediente':{'actual':(CP,None,P(fu.INT['expediente'])),'estetoscopio':(CP,None,ESTETO),'paciente':(CP,None,PAC),'pulso':(CP,None,L('M17 55 H33 L43 34 L57 75 L66 55 H83',9))},
 'agenda':{'actual':(fu.CU,ARG,P(fu.INT['agenda'])),
 'campana':(fu.CU,ARG,P(CAMPANA)),
 'reloj':(fu.CU,ARG,f'<circle cx="50" cy="54" r="31" fill="{W}"/>'+L('M50 37 V55 L62 63',9,'#2467AE')),
 'horarios':(fu.CU,ARG,''.join(R(x,y,1 if(x,y)==(41.5,55) else .45) for y in(29,55) for x in(17,41.5,66)).replace('x="41.5" y="55" width="17" height="17" rx="4.5"','x="37" y="50.5" width="26" height="26" rx="7"'))},
 'compras':{'actual':(TK,None,P(fu.INT['compras'])),
 'bolsa':(BOLSA,'asa',P(RECIBO)),
 'paquete':(TK,None,CUBO),
 'pesos':(TK,None,L('M64 34 C61 29 56 27 50 27 C42 27 36 31.5 36 38 C36 45 42 47 50 48.5 C58 50 64.5 52.5 64.5 60 C64.5 67 58 71 50 71 C43 71 38 68.5 35 63 M50 17 V26 M50 72 V80',9))}}
def svg(a,k):
    d,p,x=X[a][k];i=a+k;asa=p=='asa';tar=p=='tarjeta';p=None if asa or tar else p;cor=fu.FON+(fu.pieza(p,'#000',True) if p else '')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-8 -18 126 126" role="img" aria-label="{a}"><defs>{g.grad("g"+i,g.APPS)}<mask id="m{i}" {fu.CAJA}>{cor}</mask>{f'<mask id="t{i}" {fu.CAJA}>{fu.FON}<path d="{d}" fill="#000" stroke="#000" stroke-width="10"/></mask>' if tar else ''}</defs>{f'<g mask="url(#t{i})"><path transform="translate(12 -12)" d="{d}" fill="{g.PZ}"/></g>' if tar else ''}{L('M28 6 C28 -20 72 -20 72 6',8,g.PZ) if asa else ''}<g mask="url(#m{i})"><path d="{d}" fill="url(#g{i})"/>{x}</g>{fu.pieza(p,g.PZ) if p else ""}</svg>'
u=lambda s:'data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode()
T={'grupos':('GruposManik','Grupos<b>Manik</b>','Quien administra un grupo da de alta a sus médicos y consultorios, y configura cómo trabajan.',{'actual':('Dos personas','El de ahora. Dice «contactos» o «equipo», no «clínica».'),'edificio':('Edificio con médicos','El edificio son los consultorios y las personas, los médicos. Muestra lo que se da de alta.'),'organigrama':('Organigrama','Dice que alguien está a cargo de varios. Es abstracto: sirve para cualquier empresa.'),'gafete':('Gafete de médico','Claro para dar de alta a un médico. Deja fuera los consultorios y parece perfil personal.')},'edificio'),
 'impulsa':('ImpulsaManik','Impulsa<b>Manik</b>','El médico crea campañas para atraer pacientes nuevos, recuperar a los que no han vuelto y anunciar promociones.',{'actual':('Flecha que sube','La de ahora. Dice «estadísticas» o «ganancias», no «campaña».'),'megafono':('Mensaje con megáfono','El globo es el mensaje que le llega al paciente y el megáfono, la campaña. Sirve para los tres usos.'),'paciente':('Mensaje con paciente nuevo','Dice a quién buscas, pero parece «agregar contacto» y olvida a quienes regresan.'),'promocion':('Etiqueta con descuento','Muy clara para promociones. Deja fuera los otros dos usos y suena a tienda.')},'megafono'),
 'farmacia':('FarmaciaManik','Farmacia<b>Manik</b>','El médico que tiene farmacia propia surte ahí las recetas de sus pacientes.',{'actual':('Cápsula con cruz','El de ahora. Dice «medicina», pero no «receta».'),'frasco':('Frasco con ℞','El frasco es la farmacia y ℞ es el signo de la receta. Cuenta las dos cosas.'),'receta':('Receta con cápsula','La hoja es la receta. Se puede confundir con recetar, que ocurre en Expediente.'),'local':('Local con cápsula','El toldo dice «mi farmacia». No menciona la receta.')},'frasco'),
 'expediente':('ExpedienteManik','Expediente<b>Manik</b>','El médico lleva el historial de sus pacientes y atiende las citas.',{'actual':('Renglones','El de ahora. Dice «documento»: podría ser de cualquier oficina.'),'estetoscopio':('Carpeta con estetoscopio','La carpeta es el historial y el estetoscopio, la consulta. Cuenta las dos cosas.'),'paciente':('Carpeta con paciente','Muy claro como ficha del paciente. No dice que ahí se atiende.'),'pulso':('Carpeta con pulso','Suena a salud, pero repite la línea del logotipo y le quita fuerza a la M.')},'estetoscopio'),
 'agenda':('AgendaManik','Agenda<b>Manik</b>','La asistente programa las citas de sus médicos y les ayuda con los recordatorios.',{'actual':('Palomita','La de ahora. Dice «tarea terminada», no «cita» ni «recordatorio».'),'campana':('Calendario con campana','El calendario es la cita y la campana, el recordatorio. Cuenta las dos cosas.'),'reloj':('Calendario con reloj','Cita a una hora. Es la más común en otras apps y no menciona los recordatorios.'),'horarios':('Horarios con uno apartado','Cuenta el momento exacto de programar. A 24 px los cuadros se confunden.')},'campana'),
 'compras':('ComprasManik','Compras<b>Manik</b>','El médico compra paquetes y suscripciones de MedicalManik, y factura las citas a sus pacientes.',{'actual':('Ticket','El de ahora. Habla de facturar y deja fuera la compra.'),'bolsa':('Bolsa con recibo','La bolsa es la compra y el recibo, la factura. Cuenta las dos cosas.'),'paquete':('Ticket con paquete','Se entiende como envío o almacén, y aquí no se envía nada.'),'pesos':('Ticket con signo de pesos','Muy claro como cobro. No dice que también se compra.')},'bolsa')}
def sec(a):
    n,nm,q,o,rec=T[a];li=''.join(f'<li class="{"rec" if k==rec else ""}"><img src="{u(svg(a,k))}" width="112" height="112" alt=""><h3>{t}</h3><p>{d}</p><div class="tam">'+''.join(f'<img src="{u(svg(a,k))}" width="{z}" height="{z}" alt="">' for z in(46,32,24,16))+f'</div><p class="et">{"Mi recomendación" if k==rec else "Actual" if k=="actual" else ""}</p></li>' for k,(t,d) in o.items())
    return f'<section><h2>{n}</h2><p>{q}</p><ul class="op">{li}</ul></section>'
if __name__=='__main__':
    os.makedirs(D+'/svg',exist_ok=True)
    for a in X:
        for k in X[a]: open(f'{D}/svg/{a}-{k}.svg','w').write(svg(a,k))
    MA=u(g.madre());nav=''.join(f'<div class="nav"><span class="mm"><img src="{u(svg(a,T[a][4]))}" width="46" height="46" alt="">{T[a][1]}</span><img src="{MA}" width="28" height="28" alt="MedicalManik"></div>' for a in T)
    open(D+'/propuesta.html','w').write(open(D+'/plantilla.html').read().replace('/*SEC*/',''.join(map(sec,T))).replace('/*NAV*/',nav))
