# Íconos a color de las secciones · Nisa Nabani · r01 (2026-12-31). Uso: python3 gen.py → svg/ y secciones.html
# Separador = sección (va dentro de la carpeta = módulo). Mismas claves que ../menu-r01/menu.json.
import os,json,base64,importlib.util as iu
D=os.path.dirname(os.path.abspath(__file__));os.chdir(D)
def carga(n,f):
    sp=iu.spec_from_file_location(n,f);m=iu.module_from_spec(sp);sp.loader.exec_module(m);os.chdir(D);return m
mod=carga('mod','../modulos-r01/gen.py');eve=carga('eve','../eventos-r02/gen.py');reg=mod.reg
P,T,C,R,AZ,LI,DO=reg.P,reg.T,reg.C,reg.R,reg.AZ,reg.LI,reg.DO
MENU=json.load(open('../menu-r01/menu.json'))['menu'];NOM={}
for m in MENU:
    for s in m['secciones']: NOM.setdefault(s['icono'],s['nombre'])
def dib(k,A,L,B):   # A objeto, L acento, B fondo (cortes)
    ST=lambda w=11:f'stroke="{B}" stroke-width="{w}" paint-order="stroke" stroke-linejoin="round"'
    LIN=lambda d:T(d,B,7)
    HOJ=lambda l='M22 36 H50 M22 53 H42 M22 70 H36':P('M14 4 H50 L74 28 V88 A8 8 0 0 1 66 96 H14 A8 8 0 0 1 6 88 V12 A8 8 0 0 1 14 4 Z',A)+LIN(l)
    LIB=lambda l='M36 25 H64 M36 42 H46':P('M22 4 H72 A8 8 0 0 1 80 12 V88 A8 8 0 0 1 72 96 H22 A8 8 0 0 1 14 88 V12 A8 8 0 0 1 22 4 Z',A)+T('M8 25 H20 M8 48 H20 M8 71 H20',B,15)+T('M8 25 H20 M8 48 H20 M8 71 H20',A,7)+LIN(l)
    TAB=lambda l='M22 36 H56 M22 53 H38',c=A:R(6,11,68,85,9,A)+R(24,3,32,17,5,c,ST(8))+LIN(l)
    cir=C(70,70,25,L,ST())
    PAL=cir+T('M59 70.500 L67 78.500 L82 62',B,7.5);REL=cir+T('M70 56 V71 L80 77',B,7.5)
    PES=cir+T('M78 61 C75 56 62 56 62 63.500 C62 71 78 68 78 76 C78 84 64 84 61 78 M70 52 V88',B,5.500)
    GOT=P('M70 39 C70 39 94 63 94 76 A24 22 0 0 1 46 76 C46 63 70 39 70 39 Z',L,ST())
    MAN=P('M71 54 C64 49 46 48 46 68 C46 85 56 98 64 98 C67 98 68 96 71 96 C74 96 75 98 78 98 C86 98 96 85 96 68 C96 48 78 49 71 54 Z',L,ST())+T('M71 52 C71 45 74 40 79 37',B,17)+T('M71 51 C71 45 74 41 79 37',L,7)
    hj='M67 78 C50 78 42 67 42 53 C58 53 67 63 67 78 Z M75 70 C75 53 84 43 100 43 C100 60 91 70 75 70 Z'
    BRO=T('M71 92 V72',B,19)+P(hj,L,ST())+T('M71 93 V72',L,8)+P(hj,L)
    VAS=P('M46 50 H96 L91 91 A7 7 0 0 1 84 98 H58 A7 7 0 0 1 51 91 Z',L,ST())+P('M56 58 H86 L84.500 69 H57.500 Z',B)
    LAP='<g transform="rotate(42 70 66)">'+P('M61 34 A5 5 0 0 1 66 29 H76 A5 5 0 0 1 81 34 V84 L71 101 L61 84 Z',L,ST())+T('M61 43 H81',B,5,'butt')+'</g>'
    CHA=P('M3 60 A6 6 0 0 1 9 54 H18 A6 6 0 0 1 24 60 V76 H76 V60 A6 6 0 0 1 82 54 H91 A6 6 0 0 1 97 60 V87 A9 9 0 0 1 88 96 H12 A9 9 0 0 1 3 87 Z',A)
    EJE=T('M9 8 V84 A7 7 0 0 0 16 91 H94',A,10)
    def hoja(a,c,x=50,y=90,h=80,w=15,e=''): return f'<g transform="rotate({a} {x} {y})">'+P(f'M{x} {y-h} C{x+w} {y-h*.55} {x+w*.9} {y-h*.2} {x} {y} C{x-w*.9} {y-h*.2} {x-w} {y-h*.55} {x} {y-h} Z',c,e)+'</g>'
    BOT=lambda c,x=0:P(f'M{42+x} 3 H{58+x} V22 C{58+x} 28 {66+x} 30 {66+x} 40 V61 A5 5 0 0 1 {61+x} 66 H{39+x} A5 5 0 0 1 {34+x} 61 V40 C{34+x} 30 {42+x} 28 {42+x} 22 Z',c)+T(f'M{41+x} 12 H{59+x}',B,5,'butt')
    if k=='muestras-hoy': return R(6,3,46,13,6,A)+P('M13 13 H45 V80 A16 16 0 0 1 13 80 Z',A)+P('M21 25 H37 V44 H21 Z',B)+REL
    if k=='file-check': return HOJ()+PAL
    if k=='recepcion-muestras': return CHA+R(29,3,42,12,6,L)+P('M35 12 H65 V51 A15 15 0 0 1 35 51 Z',L)+P('M43 22 H57 V34 H43 Z',B)
    if k=='recepcion-bebidas': return CHA+BOT(L)
    if k=='recepcion-aguas': return CHA+P('M50 2 C50 2 73 26 73 43 A23 22 0 0 1 27 43 C27 26 50 2 50 2 Z',L)
    if k=='notebook-pen': return LIB('M36 25 H64 M36 42 H52')+LAP
    if k=='clipboard-list': return '<g transform="translate(10 0)">'+R(6,11,68,85,9,A)+R(24,3,32,17,5,L,ST(8))+LIN('M37 38 H58 M37 57 H58 M37 76 H58 M22 38 H22.1 M22 57 H22.1 M22 76 H22.1')+'</g>'
    if k=='file-pen-line': return HOJ('M22 36 H48 M22 53 H36')+LAP
    if k=='bitacora-aguas': return LIB('M36 22 H64')+GOT
    if k=='bitacora-alimentos': return LIB('M36 22 H64')+MAN
    if k=='bitacora-suelos': return LIB('M36 22 H64')+BRO
    if k=='bitacora-bebidas': return LIB('M36 22 H64')+VAS
    if k=='ficha-aguas': return TAB('M20 36 H46 M20 53 H34')+GOT
    if k=='ficha-alimentos': return TAB('M20 36 H54 M20 53 H34')+MAN
    if k=='clipboard-clock': return TAB()+REL
    if k=='registros-calidad': return reg.dib('calidad',A,L,B)
    if k=='beaker': return P('M10 5 H90 A5 5 0 0 1 90 15 H86 V84 A12 12 0 0 1 74 96 H26 A12 12 0 0 1 14 84 V15 H10 A5 5 0 0 1 10 5 Z',A)+P('M23 46 H77 V82 A6 6 0 0 1 71 88 H29 A6 6 0 0 1 23 82 Z',B)+P('M29 58 C36 52 43 52 50 58 C57 64 64 64 71 58 V78 A4 4 0 0 1 67 82 H33 A4 4 0 0 1 29 78 Z',L)+LIN('M58 27 H76')
    if k=='file-exclamation-point': return HOJ()+P('M65 47 A6 6 0 0 1 75.5 47 L98 88 A6 6 0 0 1 93 97 H47.5 A6 6 0 0 1 42.5 88 Z',L,ST())+T('M70.2 60 V74',B,8)+C(70.2,86,4.8,B)
    if k=='sistema-gestion': return eve.dib('gestion',A,L,B)
    if k=='file-diff': return HOJ()+cir+T('M70 55 V73 M61 64 H79 M61 82 H79',B,7)
    if k=='contact': return R(4,14,92,74,11,A)+R(14,27,36,48,6,B)+C(32,42,8.5,L)+P('M18.5 71 V68 A13.500 13 0 0 1 45.500 68 V71 Z',L)+LIN('M62 38 H82 M62 53 H82 M62 68 H74')
    if k=='receipt-text': return P('M8 6 L17 12 L26 5 L35 12 L44 5 L53 12 L62 5 L71 12 L78 6 V96 L71 90 L62 97 L53 90 L44 97 L35 90 L26 97 L17 90 L8 96 Z',A)+LIN('M22 30 H64 M22 47 H42 M22 64 H36')+PES
    if k=='ticket-percent': return '<g transform="rotate(-12 50 50)">'+P('M10 20 H60 V80 H10 A7 7 0 0 1 3 73 V61 A11 11 0 0 0 3 39 V27 A7 7 0 0 1 10 20 Z',A)+P('M68 20 H90 A7 7 0 0 1 97 27 V39 A11 11 0 0 0 97 61 V73 A7 7 0 0 1 90 80 H68 Z',L)+T('M46 36 L25 64',B,7)+C(24,39,6,B)+C(47,61,6,B)+'</g>'
    if k=='key-round': return T('M42 58 L86 14',A,13)+T('M66 34 L80 48 M82 18 L94 30',A,12)+C(31,69,28,A)+C(31,69,16.5,B)+C(31,69,8.5,L)
    if k=='banknote-check': return R(2,10,94,58,9,A)+C(36,39,13,B)+C(13,39,4.5,B)+C(82,24,5,B)+PAL
    if k=='wallet': return P('M22 12 H74 A6 6 0 0 1 80 18 V34 H16 V18 A6 6 0 0 1 22 12 Z',L)+P('M4 30 A6 6 0 0 1 10 28 H84 A10 10 0 0 1 94 38 V84 A10 10 0 0 1 84 94 H14 A10 10 0 0 1 4 84 Z',A,ST(8))+R(60,48,48,26,13,B)+C(75,61,7,L)
    if k=='file-spreadsheet': return HOJ('M20 38 H60 M20 54 H36 M20 70 H36')+PES
    if k=='shopping-bag': return T('M32 36 V24 A18 18 0 0 1 68 24 V36',L,9)+P('M18 30 H82 A6 6 0 0 1 88 35.500 L93 87 A8 8 0 0 1 85 96 H15 A8 8 0 0 1 7 87 L12 35.500 A6 6 0 0 1 18 30 Z',A,ST(0))+T('M34 62 L46 74 L68 51',B,9)
    if k=='boxes': return ''.join(R(x,y,43,43,6,c)+P(f'M{x+15} {y} H{x+28} V{y+17} H{x+15} Z',B) for x,y,c in((28,4,L),(4,53,A),(53,53,A)))
    if k=='package': return P('M20 6 H43 V28 H6 L14 10 A7 7 0 0 1 20 6 Z M57 6 H80 A7 7 0 0 1 86 10 L94 28 H57 Z',A)+P('M6 36 H94 V86 A9 9 0 0 1 85 95 H15 A9 9 0 0 1 6 86 Z',A)+P('M42 4 H58 V58 L50 51 L42 58 Z',L,ST(9))
    if k=='gauge': return P('M8 84 A46 46 0 1 1 92 84 A6 6 0 0 1 87 87 H13 A6 6 0 0 1 8 84 Z',A)+T('M18 61 H26 M27.500 38.500 L33 44 M50 29 V36 M74 61 H82',B,7)+T('M50 66 L70 42',B,20)+C(50,66,15,B)+T('M50 66 L70 42',L,8.5)+C(50,66,9,L)
    if k=='chart-pie': return P('M44 14 A41 41 0 1 0 86 56 H50 A6 6 0 0 1 44 50 Z',A)+P('M55 5 A41 41 0 0 1 95 45 H60 A5 5 0 0 1 55 40 Z',L)
    if k=='chart-scatter': return EJE+C(32,64,8,A)+C(48,38,8,A)+C(66,60,8,A)+C(83,20,10.5,L)
    if k=='resultados-agave': return EJE+''.join(hoja(a,L,57,80,h,w,ST(5)) for a,h,w in((-62,46,10),(62,46,10),(-32,62,11),(32,62,11),(0,74,12)))
    if k=='circle-dollar-sign': return C(41,45,39,A)+T('M54 34 C50 25 28 25 28 37 C28 50 54 44 54 57 C54 69 32 69 27 58 M41 18 V74',B,7.5)+P('M74 42 L97 67 H84 V92 A5 5 0 0 1 79 97 H69 A5 5 0 0 1 64 92 V67 H51 Z',L,ST())
    if k=='tags': return P('M48 4 H58 A7 7 0 0 1 63 6 L95 40 A9 9 0 0 1 95 53 L70 79 Z',L)+P('M10 16 H44 A8 8 0 0 1 50 18 L80 49 A9 9 0 0 1 80 62 L51 92 A9 9 0 0 1 38 92 L6 60 A8 8 0 0 1 3 54 V23 A7 7 0 0 1 10 16 Z',A,ST(9))+C(24,37,7.5,B)
    if k=='scroll-text': return P('M26 4 H84 A10 10 0 0 1 94 14 V28 H78 V80 H16 V14 A10 10 0 0 1 26 4 Z',A)+LIN('M30 25 H62 M30 41 H62 M30 57 H52')+P('M13 72 H77 A12 12 0 0 1 77 96 H13 A12 12 0 0 1 13 72 Z',L,ST(9))
    if k=='bookmark': return R(10,5,80,91,10,A)+LIN('M25 62 H75 M25 78 H58 M25 28 H38 M25 45 H38')+P('M52 1 H78 V50 L65 39 L52 50 Z',L,ST(10))
    if k=='agave': return ''.join(hoja(a,c,50,95,h,w,ST(6)) for a,h,w,c in((-72,56,12,A),(72,56,12,A),(-46,74,14,A),(46,74,14,A),(-22,86,15,A),(22,86,15,A),(0,92,15,L)))
    if k=='barrel': return P('M24 4 H76 C88 22 92 36 92 50 C92 64 88 78 76 96 H24 C12 78 8 64 8 50 C8 36 12 22 24 4 Z',A)+T('M4 26 H96 M4 74 H96',B,6.5,'butt')+C(50,50,17,B)+P('M50 36 C50 36 60 47 60 53 A10 9.500 0 0 1 40 53 C40 47 50 36 50 36 Z',L)
    if k=='layers': return ''.join(P(f'M46 {y+2} L8 {y+20} A3 3 0 0 0 8 {y+26} L46 {y+44} A9 9 0 0 0 54 {y+44} L92 {y+26} A3 3 0 0 0 92 {y+20} L54 {y+2} A9 9 0 0 0 46 {y+2} Z',c,ST(9)) for y,c in((48,A),(25,A),(2,L)))
    if k=='truck': return P('M9 18 H56 A5 5 0 0 1 61 23 V74 H4 V23 A5 5 0 0 1 9 18 Z',A)+P('M67 36 H82 A7 7 0 0 1 88 39 L97 54 V69 A5 5 0 0 1 92 74 H67 Z',L)+P('M74 43 H81 L87 54 H74 Z',B)+''.join(C(x,76,16,B)+C(x,76,10.5,A) for x in(25,77))
    if k=='users': return C(70,30,14,L)+P('M46 84 V74 A25 23 0 0 1 96 74 V77 A7 7 0 0 1 89 84 Z',L)+C(36,27,18,A,ST(9))+P('M4 86 V79 A32 28 0 0 1 68 79 V86 A7 7 0 0 1 61 93 H11 A7 7 0 0 1 4 86 Z',A,ST(9))
    if k=='agenda-avisos': return R(5,13,84,80,10,A)+T('M27 6 V20 M67 6 V20',B,17)+T('M27 7 V19 M67 7 V19',A,8)+T('M5 35 H89',B,6,'butt')+LIN('M20 52 H34 M20 70 H30')+P('M47 85 C52 80 53 75 53 66 A18 18 0 0 1 89 66 C89 75 90 80 95 85 Z',L,ST())+C(71,94,6.5,L)
    if k=='building-2': return mod.dib('clientes',A,L,B)
    raise KeyError(k)
CUE='M12 0 H75 A12 12 0 0 1 87 12 V88 A12 12 0 0 1 75 100 H12 A12 12 0 0 1 0 88 V12 A12 12 0 0 1 12 0 Z'
PES_='M78 14 H92 A8 8 0 0 1 100 22 V46 A8 8 0 0 1 92 54 H78 Z'
def svg(k,m=''):
    cab='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" focusable="false" aria-hidden="true">'
    if m=='-1tinta': return cab+f'<mask id="s-{k}" maskUnits="userSpaceOnUse" x="0" y="0" width="100" height="100">{dib(k,"white","white","black")}</mask><path d="M0 0 H100 V100 H0 Z" fill="currentColor" mask="url(#s-{k})"/></svg>'
    return cab+f'<path d="{PES_}" fill="{DO}"/><path d="{CUE}" fill="{AZ}"/><g transform="translate(43.5 50) scale(.66) translate(-50 -50)">{dib(k,"#FFFFFF",LI,AZ)}</g></svg>'
if __name__=='__main__':
    for k in NOM:
        for m in('','-1tinta'): open(f'svg/{k}{m}.svg','w').write(svg(k,m))
    print(len(NOM),'dibujos',sum(len(m['secciones']) for m in MENU),'secciones')
    if os.path.exists('plantilla.html'):
        u=lambda s:'data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode()
        J=[{'n':m['nombre'],'k':mod.IDS[m['modulo']],'s':[[s['nombre'],s['icono']] for s in m['secciones']]} for m in MENU]
        open('secciones.html','w').write(open('plantilla.html').read().replace('/*DATOS*/',f'const M={json.dumps(J,ensure_ascii=False)},G={json.dumps({k:u(svg(k)) for k in NOM})},W={json.dumps({k:u(mod.svg(k)) for k in mod.TIPOS})};'))
