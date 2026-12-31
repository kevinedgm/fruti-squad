# Íconos de registros del laboratorio · Nisa Nabani · r01 (2026-12-31). Uso: python3 gen.py → svg/ y registros.html
# Mismo lenguaje que ../eventos-r02 y ../areas-final: objeto blanco macizo, un acento claro, cortes del color de fondo.
import os,json,base64
D=os.path.dirname(os.path.abspath(__file__));os.chdir(D);AZ,LI,DO='#052A76','#C2D225','#6F8FD6'
TIPOS={'agua':'Control de agua','destilacion':'Destilación de muestras','gases':'Consumo de gases','aseo':'Aseo del laboratorio','cristaleria':'Lavado de cristalería','calidad':'Registros de calidad'}
P=lambda d,c,x='':f'<path d="{d}" fill="{c}" {x}/>'
T=lambda d,c,w,cap='round':f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="{cap}" stroke-linejoin="round"/>'
C=lambda x,y,r,c,x2='':f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {x2}/>'
R=lambda x,y,w,h,q,c,x2='':f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{q}" fill="{c}" {x2}/>'
def estrella(x,y,r,c,x2=''): 
    q=r*.16;return P(f'M{x} {y-r} Q{x+q} {y-q} {x+r} {y} Q{x+q} {y+q} {x} {y+r} Q{x-q} {y+q} {x-r} {y} Q{x-q} {y-q} {x} {y-r} Z',c,x2)
def dib(k,A,L,B):   # A objeto, L acento, B fondo (cortes)
    ST=lambda w:f'stroke="{B}" stroke-width="{w}" paint-order="stroke" stroke-linejoin="round"'
    if k=='agua':   # gota con nivel y escala graduada
        g='M60 3 C60 3 93 40 93 63 A33 33 0 0 1 27 63 C27 40 60 3 60 3 Z'
        return P(g,A)+P('M35.5 60 C43 53 52 53 60 60 C68 67 77 67 84.5 60 V63 A24.5 24.5 0 0 1 35.5 63 Z',B if L==A else L)+T('M7 21 H24 M7 41 H17 M7 61 H17 M7 81 H24',A,8.5)
    if k=='destilacion':   # matraz, refrigerante inclinado y gota al vaso
        return T('M27 17 L84 42 V58',A,8.5)+R(18.5,3,17,42,4.5,A)+C(27,69,25,A)+T('M45 25 L72 37',B,27,'butt')+T('M47 25.8 L70 36.1',L,17)+P('M11.5 69 H42.5 A15.5 15.5 0 0 1 11.5 69 Z',B)+P('M70 67 H98 V87 A8 8 0 0 1 90 95 H78 A8 8 0 0 1 70 87 Z',A)
    if k=='gases':  # cilindro y manómetro
        return R(19,3,26,9,4,A)+R(27,8,10,16,2,A)+P('M8 44 A24 24 0 0 1 56 44 V88 A8 8 0 0 1 48 96 H16 A8 8 0 0 1 8 88 Z',A)+C(69,56,26,L,ST(14))+T('M69 56 L80 45',B,7.5)+C(69,56,6,B)
    if k=='aseo':   # escoba y destello
        return '<g transform="translate(3 -5) rotate(38 50 50) scale(.93) translate(2 0)">'+R(45.5,9,9,41,4.5,A)+R(33,44,34,13,4,A)+P('M32 62 H68 L77 100 A4 4 0 0 1 73 105 H27 A4 4 0 0 1 23 100 Z',A)+T('M42 80 L39.5 107 M58 80 L60.5 107',B,5.5,'butt')+'</g>'+estrella(24,24,20,L)
    if k=='cristaleria':   # matraz sobre espuma
        return R(33,3,34,10,5,A)+P('M39 9 H61 V34 L87 80 A9 9 0 0 1 79 93 H21 A9 9 0 0 1 13 80 L39 34 Z',A)+''.join(C(x,y,r,B) for x,y,r in((17,82,20),(41,76,22),(66,80,21),(86,86,17)))+P('M4 82 A13 13 0 0 1 22 70 A17 17 0 0 1 52 66 A15 15 0 0 1 78 74 A12 12 0 0 1 97 86 A10 10 0 0 1 87 96 H16 A13 13 0 0 1 4 82 Z',L)+C(84,30,9,L)
    # calidad: libreta con anillas e insignia con palomita
    return P('M22 5 H72 A8 8 0 0 1 80 13 V87 A8 8 0 0 1 72 95 H22 A8 8 0 0 1 14 87 V13 A8 8 0 0 1 22 5 Z',A)+T('M8 25 H20 M8 45 H20 M8 65 H20',B,15)+T('M8 25 H20 M8 45 H20 M8 65 H20',A,7)+T('M36 26 H64 M36 42 H48',B,7)+P('M57 74 V99 L69 91 L81 99 V74 Z',L,ST(11))+C(69,62,21,L,ST(11))+P('M57 74 V99 L69 91 L81 99 V74 Z',L)+T('M59.5 62.5 L66.5 69.5 L79 55.5',B,7)
HOJA='M20 0 H69 L100 31 V80 A20 20 0 0 1 80 100 H20 A20 20 0 0 1 0 80 V20 A20 20 0 0 1 20 0 Z'
ESC={'agua':.70,'destilacion':.71,'gases':.70,'aseo':.70,'cristaleria':.70,'calidad':.70}
def svg(k,m=''):
    n=TIPOS[k];cab=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="{n}"><title>{n}</title>'
    if m=='-1tinta': return cab+f'<mask id="r{k}" maskUnits="userSpaceOnUse" x="0" y="0" width="100" height="100">{dib(k,"white","white","black")}</mask><path d="M0 0 H100 V100 H0 Z" fill="currentColor" mask="url(#r{k})"/></svg>'
    return cab+f'<path d="{HOJA}" fill="{AZ}"/><path d="M69 0 L100 31 H79 A10 10 0 0 1 69 21 Z" fill="{DO}"/><g transform="translate(48 56) scale({ESC[k]}) translate(-50 -50)">{dib(k,"#FFFFFF",LI,AZ)}</g></svg>'
# Versión de línea para el menú: mismas medidas que el g-icon del sistema (24, trazo 2, puntas redondas). «aseo» = broom de Lucide (ISC) + destello.
LINEA={
'agua':['M15 22a7 7 0 0 0 7-7c0-2-1-3.9-3-5.5s-3.5-4-4-6.5c-.5 2.5-2 4.9-4 6.5S8 13 8 15a7 7 0 0 0 7 7','M8 15.2c2.4-1.6 4.6-1.6 7 0s4.6 1.6 7 0','M2 4h5','M2 10h3','M2 16h2','M2 22h5'],
'destilacion':['M3.5 2h7', 'M5 2v9.42a5 5 0 1 0 4 0V2', 'M2.2 17h9.6', 'm9 5 8.6 3.2A2.1 2.1 0 0 1 19 10.2V12', 'M16 16v4a2 2 0 0 0 2 2h2a2 2 0 0 0 2-2v-4'],
'gases':['M5 2h5', 'M7.5 2v3.5', 'M10 22H5a2 2 0 0 1-2-2V10a4.5 4.5 0 0 1 9 0', 'M22 17a5 5 0 1 1-10 0 5 5 0 0 1 10 0', 'm17 17 3.5-3.5'],
'aseo':['M13.5 10.5 22 2','M14.734 13.841a2 2 0 0 0-.314-2.42L12.58 9.58a2 2 0 0 0-2.421-.314l-7.657 4.461A1 1 0 0 0 2.3 15.3l6.403 6.403a1 1 0 0 0 1.571-.204z','m5 18 2-2','m7.699 10.7 5.602 5.601','M5 3v4','M7 5H3'],
'cristaleria':['M8.5 2h7','M10 2v5.2L7.9 11','M14 2v5.2l2.1 3.8','M5.8 22a3.6 3.6 0 0 1-.5-7.1 3.9 3.9 0 0 1 6.7-.9 3.9 3.9 0 0 1 6.7.9 3.6 3.6 0 0 1-.5 7.1z','M22 7a1.5 1.5 0 1 1-3 0 1.5 1.5 0 0 1 3 0'],
'calidad':['M2 7h4', 'M2 12h4', 'M2 17h4', 'M8 22H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h11a2 2 0 0 1 2 2v3.5', 'M10 7h4', 'M22 16.5a5.5 5.5 0 1 1-11 0 5.5 5.5 0 0 1 11 0', 'm14.2 16.7 1.7 1.7 3-3.3']}
linea=lambda k:'<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" focusable="false" aria-hidden="true">'+''.join(f'<path d="{d}"/>' for d in LINEA[k])+'</svg>'
if __name__=='__main__':
    os.makedirs('svg',exist_ok=True)
    for k in TIPOS:
        for m in('','-1tinta'): open(f'svg/{k}{m}.svg','w').write(svg(k,m))
    for k in TIPOS: open(f'svg/{k}-linea.svg','w').write(linea(k))
    if os.path.exists('plantilla.html'):
        u=lambda s:'data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode()
        ot={'areas':[u(open(f'../areas-final/svg/{k}.svg').read()) for k in('aguas','alimentos','ambiental')],'eventos':[u(open(f'../eventos-r02/svg/{k}.svg').read()) for k in('tecnicos','gestion','anuncios')]}
        open('registros.html','w').write(open('plantilla.html').read().replace('/*DATOS*/',f'const N={json.dumps(TIPOS,ensure_ascii=False)},G={json.dumps({k:u(svg(k)) for k in TIPOS})},I={json.dumps({k:linea(k) for k in TIPOS})},O={json.dumps(ot)};'))
