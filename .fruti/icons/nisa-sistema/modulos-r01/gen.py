# Íconos a color de los módulos · Nisa Nabani · r01 (2026-12-31). Uso: python3 gen.py → svg/ y modulos.html
# Trazos y color de ../registros-r01; carpeta = módulo. Los nombres salen de ../menu-r01/menu.json.
import os,json,math,base64,importlib.util as iu
D=os.path.dirname(os.path.abspath(__file__));os.chdir(D)
sp=iu.spec_from_file_location('reg','../registros-r01/gen.py');reg=iu.module_from_spec(sp);sp.loader.exec_module(reg);os.chdir(D)
P,T,C,R,AZ,LI,DO=reg.P,reg.T,reg.C,reg.R,reg.AZ,reg.LI,reg.DO
IDS={11:'muestras',3:'bebidas',6:'aguas-alimentos',14:'calidad',2:'clientes',10:'cobranza',9:'compras',4:'reportes',12:'catalogos',1:'administracion',13:'versiones'}
MENU=json.load(open('../menu-r01/menu.json'))['menu'];TIPOS={IDS[m['modulo']]:m['nombre'] for m in MENU}
def dib(k,A,L,B):   # A objeto, L acento, B fondo (cortes)
    ST=lambda w:f'stroke="{B}" stroke-width="{w}" paint-order="stroke" stroke-linejoin="round"'
    if k=='muestras': return P('M14 5 H50 L72 27 V87 A8 8 0 0 1 64 95 H14 A8 8 0 0 1 6 87 V13 A8 8 0 0 1 14 5 Z',A)+T('M20 34 H44 M20 52 H40 M20 70 H36',B,7.5)+P('M56 40 H88 V80 A16 16 0 0 1 56 80 Z',L,ST(12))+R(50,32,44,12,6,L)+P('M64 50 H80 V62 H64 Z',B)
    if k=='bebidas': return R(22,2,20,13,4,A)+P('M24 18 H40 V32 C40 40 54 42 54 56 V88 A8 8 0 0 1 46 96 H18 A8 8 0 0 1 10 88 V56 C10 42 24 40 24 32 Z',A)+P('M50 50 H94 L90 90 A7 7 0 0 1 83 96 H61 A7 7 0 0 1 54 90 Z',L,ST(12))+P('M59.500 58 H84.500 L83.500 68 H60.500 Z',B)
    if k=='aguas-alimentos': return P('M34 3 C34 3 62 34 62 54 A28 28 0 0 1 6 54 C6 34 34 3 34 3 Z',A)+P('M71 52 C64 47 45 46 45 67 C45 84 55 97 63 97 C67 97 68 95 71 95 C74 95 75 97 79 97 C87 97 97 84 97 67 C97 46 78 47 71 52 Z',L,ST(12))+T('M71 50 C71 42 74 36 80 32',B,18)+T('M71 48 C71 42 74 37 79 33',L,7)
    if k=='calidad':
        o=[(50+(33 if i%2 else 37.5)*math.cos(math.pi*i/12),36+(33 if i%2 else 37.5)*math.sin(math.pi*i/12)) for i in range(24)]
        return P('M20 56 L12 92 L28 88 L38 100 L50 66 L62 100 L72 88 L88 92 L80 56 Z',L)+P('M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in o)+' Z',A,f'stroke="{B}" stroke-width="10" paint-order="stroke" stroke-linejoin="round"')+T('M34 37 L45 48 L66 25',B,9.500)
    if k=='clientes': return P('M14 4 H48 A8 8 0 0 1 56 12 V96 H6 V12 A8 8 0 0 1 14 4 Z',A)+''.join(R(x,y,9,10,2,B) for x in(17,36) for y in(19,39,59))+P('M58 42 H86 A8 8 0 0 1 94 50 V96 H50 V50 A8 8 0 0 1 58 42 Z',L,ST(11))+''.join(R(x,y,8,9,2,B) for x in(60,76) for y in(55,73))
    if k=='cobranza': return C(62,25,23,L)+T('M69 17 C66 13 55 13 55 19.500 C55 27 69 23 69 30.500 C69 37 58 37 55 33 M62 10 V40',B,5)+R(3,52,17,44,5,A)+P('M26 57 C36 50 45 53 52 59 H65 A8 8 0 0 1 66 75 H70 L86 62 A8 8 0 0 1 97 73 L75 92 C70 96 64 97 57 95 L26 89 Z',A)+T('M48 75 H65',B,5.500)
    if k=='compras': return R(34,8,24,30,4,L)+R(62,20,20,18,4,L)+T('M4 14 H12 A5 5 0 0 1 17 18 L28 72 H82',A,10)+P('M20 42 H96 L89 66 A6 6 0 0 1 83 70 H28 Z',A)+C(37,88,9,A)+C(75,88,9,A)
    if k=='reportes': return R(8,46,20,38,5,A)+R(40,28,20,56,5,A)+R(72,6,20,78,5,L)+R(2,89,96,9,4.500,A)
    if k=='catalogos': return R(5,8,23,88,5,A)+R(34,20,23,76,5,A)+T('M12 26 H21 M12 78 H21 M41 38 H50 M41 78 H50',B,6)+'<g transform="rotate(-14 80 96)">'+R(66,14,23,82,5,L)+T('M73 32 H82 M73 78 H82',B,6)+'</g>'
    if k=='administracion': return ''.join(f'<rect x="40" y="2" width="20" height="26" rx="5" fill="{A}" transform="rotate({a} 50 50)"/>' for a in range(0,360,45))+C(50,50,35,A)+C(50,50,20,B)+C(50,50,12.500,L)
    return T('M22 28 A38 38 0 1 1 13 59',A,11)+P('M12 13 L14 38 L38 31 Z',A,f'stroke="{A}" stroke-width="5" stroke-linejoin="round"')+T('M51 30 V53 L67 64',L,10.500)
CUE='M13 13 H87 A13 13 0 0 1 100 26 V84 A13 13 0 0 1 87 97 H13 A13 13 0 0 1 0 84 V26 A13 13 0 0 1 13 13 Z'
PES='M12 1 H37 A9 9 0 0 1 44 4.500 L55 19 V34 H0 V13 A12 12 0 0 1 12 1 Z'
ESC={'administracion':.62,'versiones':.62}
def svg(k,m=''):
    n=TIPOS[k];cab=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="{n}"><title>{n}</title>'
    if m=='-1tinta': return cab+f'<mask id="m{k}" maskUnits="userSpaceOnUse" x="0" y="0" width="100" height="100">{dib(k,"white","white","black")}</mask><path d="M0 0 H100 V100 H0 Z" fill="currentColor" mask="url(#m{k})"/></svg>'
    return cab+f'<path d="{PES}" fill="{DO}"/><path d="{CUE}" fill="{AZ}"/><g transform="translate(50 55.5) scale({ESC.get(k,.64)}) translate(-50 -50)">{dib(k,"#FFFFFF",LI,AZ)}</g></svg>'
if __name__=='__main__':
    for k in TIPOS:
        for m in('','-1tinta'): open(f'svg/{k}{m}.svg','w').write(svg(k,m))
    if os.path.exists('plantilla.html'):
        u=lambda s:'data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode();le=lambda f:u(open(f).read())
        F=[['Cuadro','División',[le(f'../areas-final/svg/{k}.svg') for k in('aguas','alimentos','ambiental')]],['Círculo','Evento',[le(f'../eventos-r02/svg/{k}.svg') for k in('tecnicos','gestion','anuncios')]],['Hoja','Registro',[le(f'../registros-r01/svg/{k}.svg') for k in('agua','gases','calidad')]],['Carpeta','Módulo',[u(svg(k)) for k in('muestras','cobranza','reportes')]]]
        J=[{'k':IDS[m['modulo']],'n':m['nombre'],'s':len(m['secciones'])} for m in MENU]
        open('modulos.html','w').write(open('plantilla.html').read().replace('/*DATOS*/',f'const M={json.dumps(J,ensure_ascii=False)},G={json.dumps({k:u(svg(k)) for k in TIPOS})},F={json.dumps(F,ensure_ascii=False)};'))
