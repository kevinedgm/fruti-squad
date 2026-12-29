# Paquete final · «Acercamiento», azul liso (aprobado 2026-12-28). Uso: python3 gen.py && node png.cjs
# dibujos.json: por app, lista de [objeto, calado] en retícula de 100. Cuatro salidas: normal (con M tenue), -chico (sin M), -1tinta y el sello madre.
import os,json,re
D=os.path.dirname(os.path.abspath(__file__));os.chdir(D)
from m_original import M_ORIGINAL
AZ,BL,CI,TINTA,NOCHE='#234899','#F8FAFD','#00BDD0','#14213D','#0F1C3F'
LUZ=[(.25,'#1D4B9D'),(.4,'#2467AE'),(.51,'#2F7DB8'),(.66,'#3C9EC4'),(.8,'#4AC0D3'),(1,'#4DC5D5')]
CU='M21 0 H79 A21 21 0 0 1 100 21 V79 A21 21 0 0 1 79 100 H21 A21 21 0 0 1 0 79 V21 A21 21 0 0 1 21 0 Z'
F=json.load(open('dibujos.json'))
APPS={'expediente':('Expediente','médicos: historial de pacientes y consultas'),'agenda':('Agenda','asistentes: citas y recordatorios de sus médicos'),'compras':('Compras','médicos: suscripciones, compra de paquetes y facturación'),'farmacia':('Farmacia','médicos con farmacia: surtir recetas'),'impulsa':('Impulsa','médicos: campañas para atraer y recuperar pacientes'),'grupos':('Grupos','administradores de grupos: médicos, consultorios y configuración'),'dental':('Dental','consultorio dental'),'suscripciones':('Mis suscripciones','planes y pagos de la cuenta'),'administracion':('Administración','uso interno, equipo MedicalManik')}
nombre=lambda k:APPS[k][0]+('' if k=='suscripciones' else 'Manik')
CAJA='maskUnits="userSpaceOnUse" x="-30" y="-30" width="160" height="160"';neg=lambda s:s.replace('#fff','#000')
def svg(k,modo=''):
    i=f'{k}{modo}';n=nombre(k);cab=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="{n}"><title>{n}</title><defs><clipPath id="c-{i}"><path d="{CU}"/></clipPath>'
    filo=lambda c:f'<path clip-path="url(#c-{i})" d="{CU}" fill="none" stroke="{c}" stroke-width="7"/>'
    ob=''.join(f'<g fill="#000">{neg(s)}</g><g fill="#fff">{q}</g>' for s,q in F[k])
    if modo=='1tinta': return cab+f'<mask id="k-{i}" {CAJA}><path d="{CU}" fill="#fff"/>{ob}</mask></defs><path d="{CU}" fill="currentColor" mask="url(#k-{i})"/>{filo("currentColor")}</svg>'
    df=o=m=''
    for z,(s,q) in enumerate(F[k]): df+=f'<mask id="k-{i}{z}" {CAJA}><g fill="#fff">{s}</g><g fill="#000">{neg(q)}</g></mask>';o+=f'<path d="{CU}" fill="{BL}" mask="url(#k-{i}{z})"/>'
    if not modo:
        h=re.sub(r'stroke-width="([\d.]+)"',lambda z:f'stroke-width="{float(z[1])+8}"',neg(''.join(s for s,_ in F[k])))
        df+=f'<mask id="h-{i}" {CAJA}><rect x="-30" y="-30" width="160" height="160" fill="#fff"/><g fill="#000" stroke="#000" stroke-width="8">{h}</g></mask>'
        m=f'<g clip-path="url(#c-{i})"><path mask="url(#h-{i})" d="{M_ORIGINAL}" fill="#fff" fill-opacity=".14"/></g>'
    return cab+df+f'</defs><path d="{CU}" fill="{AZ}"/>{m}{o}{filo(AZ)}</svg>'
GR=lambda i:f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="0" y1="100" x2="100" y2="0">'+''.join(f'<stop offset="{a}" stop-color="{b}"/>' for a,b in LUZ)+'</linearGradient>'
def madre(mono=False):
    cab=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="MedicalManik"><title>MedicalManik</title><defs>'
    if mono: return cab+f'<mask id="m-mm1" {CAJA}><rect x="-30" y="-30" width="160" height="160" fill="#fff"/><path d="{M_ORIGINAL}" fill="#000"/></mask></defs><path d="{CU}" fill="currentColor" mask="url(#m-mm1)"/></svg>'
    return cab+GR('g-mm')+f'<clipPath id="c-mm"><path d="{CU}"/></clipPath></defs><path d="{CU}" fill="url(#g-mm)"/><path clip-path="url(#c-mm)" d="{M_ORIGINAL}" fill="{BL}"/></svg>'
W=lambda f,s:open(f'svg/{f}.svg','w').write(s)
W('medicalmanik',madre());W('medicalmanik-1tinta',madre(True))
L=open('svg/medicalmanik-logotipo.svg').read()  # solo el cuadro pasa a la luz del logotipo; la palabra es la original y no se toca
if 'g-lt' not in L: a=f'<path d="{CU}" fill="#234899"/>';assert L.count(a)==1;W('medicalmanik-logotipo',L.replace(a,'<defs>'+GR('g-lt')+f'</defs><path d="{CU}" fill="url(#g-lt)"/>'))
for k in APPS: W(k,svg(k));W(k+'-chico',svg(k,'chico'));W(k+'-1tinta',svg(k,'1tinta'))
def lum(h): c=[int(h[i:i+2],16)/255 for i in(1,3,5)];c=[x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c];return .2126*c[0]+.7152*c[1]+.0722*c[2]
cr=lambda a,b:round((max(lum(a),lum(b))+.05)/(min(lum(a),lum(b))+.05),2)
json.dump({'ecosistema':'Ecosistema Manik','empresa':'MedicalManik','patron_nombre':'<Producto>Manik, producto en 400 y Manik en 600','linea':BL,'acento_marca':{'hex':CI,'uso':'acento gráfico; no como fondo de texto ni de producto (2.29:1 con blanco)'},'tinta':TINTA,'noche':NOCHE,
 'productos':{n:{'hex':AZ,'para':q,'contraste_blanco':cr(AZ,'#FFFFFF'),'contraste_noche':cr(AZ,NOCHE)} for n,q in [('MedicalManik','sello madre')]+list(APPS.values())},
 'sello':{'fondo':AZ,'objeto':BL,'contraste_objeto':cr(AZ,BL),'m_tenue':'#FFFFFF al 14 %, desde 32 px','radio':'21 % del lado','madre_degradado':LUZ,'barra':'#FFFFFF'}},open('tema.json','w'),ensure_ascii=False,indent=2)
im=lambda f,z:f'<img src="svg/{f}.svg" width="{z}" height="{z}" alt="">';T=list(APPS)
nm=lambda k:APPS[k][0]+('' if k=='suscripciones' else '<b>Manik</b>')
open('lamina.html','w').write(f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Sellos finales</title><link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;600&display=swap" rel="stylesheet"><style>
body{{margin:0;background:#F4F6FB;color:{TINTA};font:16px/1.4 Outfit,sans-serif;padding:36px;width:1140px;box-sizing:border-box}}h1{{font-weight:600;font-size:30px;margin:0 0 20px}}h2{{font-weight:600;font-size:17px;margin:0 0 16px}}section{{background:#fff;border:1px solid #DDE2EC;border-radius:16px;padding:22px;margin-bottom:14px}}.g{{display:grid;grid-template-columns:repeat(5,1fr);gap:26px 10px}}figure{{margin:0;display:grid;justify-items:center;gap:10px;color:{AZ};font-size:18px}}b{{font-weight:600}}.f{{display:flex;gap:16px;align-items:center;flex-wrap:wrap}}.f svg{{width:52px;height:52px}}img{{display:block}}.d{{display:grid;grid-template-columns:1fr 1fr;gap:14px}}
</style></head><body><h1>Sellos finales</h1><section>{im('medicalmanik-logotipo',1).replace('width="1" height="1"','width="386" height="66"')}</section><section><div class="g">{''.join(f'<figure>{im(k,104)}<span>{nm(k)}</span></figure>' for k in T)}</div></section>
<section><h2>48, 32, 24 y 16 px</h2><div class="f" style="gap:12px 30px">{''.join('<div class="f" style="gap:9px">'+''.join(im(k if z>=32 else k+'-chico',z) for k in T)+'</div>' for z in(48,32,24,16))}</div></section>
<div class="d"><section><h2>A una tinta</h2><div class="f" style="color:{TINTA}">{''.join(open(f'svg/{k}-1tinta.svg').read() for k in ['medicalmanik']+T)}</div></section><section style="background:{TINTA};color:#fff"><h2>A una tinta, en blanco</h2><div class="f">{''.join(open(f'svg/{k}-1tinta.svg').read().replace('-1tinta','-b').replace('id="','id="w').replace('url(#','url(#w') for k in ['medicalmanik']+T)}</div></section></div></body></html>''')
