# Paquete final · «El cuadro se vuelve el objeto», cuadro azul y objeto cian (aprobado 2026-12-30). Uso: python3 gen.py && node png.cjs
# dibujos.json: por app, posición y lado del cuadro del logotipo, y las piezas que lo rodean, en retícula de 100. {A} = color.
# Piezas que empiezan con F: una tapa que sigue el contorno del cuadro a SEP de distancia; después de | van piezas sueltas.
# Salidas: normal, -chico (sin M, 16 px), -1tinta (currentColor), -blanco (fondo oscuro) y el sello madre.
import os,json,re
CN='#3ECEDD'  # cian del objeto sobre fondo oscuro
D=os.path.dirname(os.path.abspath(__file__));os.chdir(D)
from m_original import M_ORIGINAL
AZ,BL,CI,TINTA,NOCHE='#234899','#F8FAFD','#009BB0','#14213D','#0F1C3F'
LUZ=[(.25,'#1D4B9D'),(.4,'#2467AE'),(.51,'#2F7DB8'),(.66,'#3C9EC4'),(.8,'#4AC0D3'),(1,'#4DC5D5')]
CU='M21 0 H79 A21 21 0 0 1 100 21 V79 A21 21 0 0 1 79 100 H21 A21 21 0 0 1 0 79 V21 A21 21 0 0 1 21 0 Z'
F=json.load(open('dibujos.json'))
APPS={'expediente':('Expediente','médicos: historial de pacientes y consultas'),'agenda':('Agenda','asistentes: citas y recordatorios de sus médicos'),'compras':('Suscripciones y facturación','médicos: suscripciones, compra de paquetes y facturación'),'farmacia':('Farmacia','médicos con farmacia: surtir recetas'),'impulsa':('Impulsa','médicos: campañas para atraer y recuperar pacientes'),'grupos':('Grupos','administradores de grupos: médicos, consultorios y configuración'),'dental':('Dental','consultorio dental'),'administracion':('Administración','uso interno, equipo MedicalManik')}
nombre=lambda k:APPS[k][0]+('' if k=='compras' else 'Manik')
CAJA='maskUnits="userSpaceOnUse" x="-30" y="-30" width="160" height="160"';SEP=4.5
def svg(k,modo=''):
    i=k+modo;n=nombre(k);f=F[k];e=f['lado'];tr=f'translate({f["x"]} {f["y"]}) scale({e/100})';c={'1tinta':'currentColor','blanco':'#fff'}.get(modo,AZ);p=f['piezas'];df=''
    if modo in('1tinta','blanco'): df=f'<mask id="m-{i}" {CAJA}><path d="{CU}" fill="#fff"/><path d="{M_ORIGINAL}" fill="#000"/></mask>';cu=f'<path d="{CU}" fill="{c}" mask="url(#m-{i})"/>'
    elif modo=='chico': cu=f'<path d="{CU}" fill="{c}"/>'
    else: df=f'<clipPath id="c-{i}"><rect x="-.8" y="-1" width="101.6" height="102"/></clipPath>';cu=f'<path d="{CU}" fill="{c}"/><path clip-path="url(#c-{i})" d="{M_ORIGINAL}" fill="{BL}"/>'
    if p[0]=='F':
        d,_,r=p[1:].partition('|');df+=f'<mask id="r-{i}" {CAJA}><rect x="-30" y="-30" width="160" height="160" fill="#fff"/><g transform="{tr}"><path d="{CU}" fill="#000" stroke="#000" stroke-width="{200*SEP/e:.2f}"/></g></mask>'
        p=f'<path mask="url(#r-{i})" d="{d}" fill="{{A}}"/>'+r
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="{n}"><title>{n}</title>'+(f'<defs>{df}</defs>' if df else '')+p.replace('{A}',{'1tinta':c,'blanco':CN}.get(modo,CI))+f'<g transform="{tr}">{cu}</g></svg>'
GR=lambda i:f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="0" y1="100" x2="100" y2="0">'+''.join(f'<stop offset="{a}" stop-color="{b}"/>' for a,b in LUZ)+'</linearGradient>'
def madre(mono=False):
    cab=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="MedicalManik"><title>MedicalManik</title><defs>'
    if mono: return cab+f'<mask id="m-mm1" {CAJA}><rect x="-30" y="-30" width="160" height="160" fill="#fff"/><path d="{M_ORIGINAL}" fill="#000"/></mask></defs><path d="{CU}" fill="currentColor" mask="url(#m-mm1)"/></svg>'
    return cab+GR('g-mm')+f'<clipPath id="c-mm"><path d="{CU}"/></clipPath></defs><path d="{CU}" fill="url(#g-mm)"/><path clip-path="url(#c-mm)" d="{M_ORIGINAL}" fill="{BL}"/></svg>'
W=lambda f,s:open(f'svg/{f}.svg','w').write(s)
W('medicalmanik',madre());W('medicalmanik-1tinta',madre(True))
L=open('svg/medicalmanik-logotipo.svg').read()  # solo el cuadro pasa a la luz del logotipo; la palabra es la original y no se toca
if 'g-lt' not in L: a=f'<path d="{CU}" fill="#234899"/>';assert L.count(a)==1;W('medicalmanik-logotipo',L.replace(a,'<defs>'+GR('g-lt')+f'</defs><path d="{CU}" fill="url(#g-lt)"/>'))
for k in APPS: W(k,svg(k));W(k+'-chico',svg(k,'chico'));W(k+'-1tinta',svg(k,'1tinta'));W(k+'-blanco',svg(k,'blanco'))
def lum(h): c=[int(h[i:i+2],16)/255 for i in(1,3,5)];c=[x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c];return .2126*c[0]+.7152*c[1]+.0722*c[2]
cr=lambda a,b:round((max(lum(a),lum(b))+.05)/(min(lum(a),lum(b))+.05),2)
json.dump({'ecosistema':'Ecosistema Manik','empresa':'MedicalManik','patron_nombre':'<Producto>Manik, producto en 400 y Manik en 600','linea':BL,'acento_marca':{'hex':CI,'sobre_oscuro':CN,'uso':f'objeto que rodea al cuadro en los sellos de apps; nunca texto pequeño ni botón ({cr(CI,"#FFFFFF")}:1 con blanco)'},'tinta':TINTA,'noche':NOCHE,
 'productos':{n:{'hex':AZ,'para':q,'contraste_blanco':cr(AZ,'#FFFFFF'),'contraste_noche':cr(AZ,NOCHE)} for n,q in [('MedicalManik','sello madre')]+list(APPS.values())},
 'sello':{'fondo':AZ,'m_color':BL,'contraste_m':cr(AZ,BL),'objeto':CI,'objeto_sobre_oscuro':CN,'m':'la del logotipo, completa; desde 24 px','separacion_piezas':SEP,'radio':'21 % del lado','madre_degradado':LUZ,'barra':'#FFFFFF'}},open('tema.json','w'),ensure_ascii=False,indent=2)
im=lambda f,z:f'<img src="svg/{f}.svg" width="{z}" height="{z}" alt="">';T=list(APPS)
nm=lambda k:APPS[k][0]+('' if k=='compras' else '<b>Manik</b>')
open('lamina.html','w').write(f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Sellos finales</title><link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;600&display=swap" rel="stylesheet"><style>
body{{margin:0;background:#F4F6FB;color:{TINTA};font:16px/1.4 Outfit,sans-serif;padding:36px;width:1140px;box-sizing:border-box}}h1{{font-weight:600;font-size:30px;margin:0 0 20px}}h2{{font-weight:600;font-size:17px;margin:0 0 16px}}section{{background:#fff;border:1px solid #DDE2EC;border-radius:16px;padding:22px;margin-bottom:14px}}.g{{display:grid;grid-template-columns:repeat(5,1fr);gap:26px 10px}}figure{{margin:0;text-align:center;align-content:start;display:grid;justify-items:center;gap:10px;color:{AZ};font-size:18px}}b{{font-weight:600}}.f{{display:flex;gap:16px;align-items:center;flex-wrap:wrap}}.f svg{{width:52px;height:52px}}img{{display:block}}.d{{display:grid;grid-template-columns:1fr 1fr;gap:14px}}
</style></head><body><h1>Sellos finales</h1><section>{im('medicalmanik-logotipo',1).replace('width="1" height="1"','width="386" height="66"')}</section><section><div class="g">{''.join(f'<figure>{im(k,104)}<span>{nm(k)}</span></figure>' for k in T)}</div></section>
<section><h2>48, 32, 24 y 16 px</h2><div class="f" style="gap:12px 30px">{''.join('<div class="f" style="gap:9px">'+''.join(im(k if z>=24 else k+'-chico',z) for k in T)+'</div>' for z in(48,32,24,16))}</div></section>
<div class="d"><section><h2>A una tinta</h2><div class="f" style="color:{TINTA}">{''.join(open(f'svg/{k}-1tinta.svg').read() for k in ['medicalmanik']+T)}</div></section><section style="background:{TINTA};color:#fff"><h2>A una tinta, en blanco</h2><div class="f">{''.join(open(f'svg/{k}-1tinta.svg').read().replace('-1tinta','-b').replace('id="','id="w').replace('url(#','url(#w') for k in ['medicalmanik']+T)}</div></section></div></body></html>''')
