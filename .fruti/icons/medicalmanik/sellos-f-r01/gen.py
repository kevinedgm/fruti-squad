# Sellos · fusión r01 (2026-12-28): fila 1 (la M) + fila 2 (dibujo propio). Uso: python3 gen.py → svg/<mezcla>-<color>-<app>.svg
import os,sys,json,re
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D+'/../final');from m_original import M_ORIGINAL
INT=json.load(open(D+'/../sellos-i-r02/interiores.json'));AZ,PA='#234899','#F6F8FC'
CU='M21 0 H79 A21 21 0 0 1 100 21 V79 A21 21 0 0 1 79 100 H21 A21 21 0 0 1 0 79 V21 A21 21 0 0 1 21 0 Z'
A=lambda k:open(f'{D}/../sellos-a-m-archivo/svg/{k}.svg').read()
cont=lambda k:re.search(r'<clipPath id="c-\w+"><path d="([^"]+)"',A(k))[1]
ENG=re.search(r'fill="#fff"/>.*?<path d="([^"]+)"',A('administracion'))[1]
tr=lambda d:('trazo',d);sol=lambda d:('solido',d)
# app: (contenedor, pieza del borde, color propio). Los tres últimos son nuevos, con la misma construcción.
APP={'expediente':(cont('expediente'),None,'#234899'),'agenda':(CU,tr('M14 -10 V8 M86 -10 V8'),'#007C8C'),'compras':(cont('compras'),None,'#A15C07'),'farmacia':(CU,tr('M96 -7 V15 M85 4 H107'),'#1B7F52'),'impulsa':(CU,tr('M88 12 L104 -4 M92 -4 H104 V8'),'#504CA1'),'grupos':(CU,'tarjeta','#9D469E'),'administracion':(CU,sol(ENG),'#3A4558'),
 'dental':(CU,sol('M96 -13 C97.5 -1 100 1.5 112 3 C100 4.5 97.5 7 96 19 C94.5 7 92 4.5 80 3 C92 1.5 94.5 -1 96 -13 Z'),'#1769AA'),
 'prevent':(CU,sol('M95 17 C85 10 80 5 80 -1 C80 -7 84 -10 88 -10 C91 -10 93.5 -8.5 95 -6 C96.5 -8.5 99 -10 102 -10 C106 -10 110 -7 110 -1 C110 5 105 10 95 17 Z'),'#B4375A'),
 'suscripciones':(CU,'ciclo','#6D5A9C')}
INT['dental']='M50 32 C45 32 41 25 33 25 C24 25 19 32 19 42 C19 53 25 56 27 66 C28 74 29 83 35 83 C43 83 40 63 50 63 C60 63 57 83 65 83 C71 83 72 74 73 66 C75 56 81 53 81 42 C81 32 76 25 67 25 C59 25 55 32 50 32 Z'
INT['prevent']='M50 22 C59 29 68 31 76 31 C78 31 79 32 79 34 V50 C79 66 67 77 52 84 C50.5 84.6 49.5 84.6 48 84 C33 77 21 66 21 50 V34 C21 32 22 31 24 31 C32 31 41 29 50 22 Z'
INT['suscripciones']='M28 28 H72 A9 9 0 0 1 81 37 V41 H19 V37 A9 9 0 0 1 28 28 Z M19 51 H81 V67 A9 9 0 0 1 72 76 H28 A9 9 0 0 1 19 67 Z M29 59 V67 H45 V59 Z'
CAJA='maskUnits="userSpaceOnUse" x="-8" y="-18" width="126" height="126"';FON='<rect x="-8" y="-18" width="126" height="126" fill="#fff"/>'
def pieza(p,c,corte=False):
    g=10 if corte else 0
    if p=='ciclo': return f'<path d="M104.7 12.2 A12 12 0 1 1 103 -7.4" fill="none" stroke="{c}" stroke-width="{16 if corte else 6}" stroke-linecap="round"/><path d="M110.8 -2.9 L106.5 -13.5 L99.5 -1.3 Z" fill="{c}" stroke="{c}" stroke-width="{12 if corte else 2}" stroke-linejoin="round"/>'
    return f'<path d="{p[1]}" fill="none" stroke="{c}" stroke-width="{20 if corte else 10}" stroke-linecap="round" stroke-linejoin="round"/>' if p[0]=='trazo' else f'<path d="{p[1]}" fill="{c}" fill-rule="evenodd" stroke="{c}" stroke-width="{g}" stroke-linejoin="round"/>'
def svg(m,k,propio=False,chico=False):
    d,p,col=APP[k];c=col if propio else AZ;i=f'{m}{k}';cor=FON;extra='';x=INT[k]
    if m=='b' and p and p!='tarjeta' and k!='agenda': p=None   # en B el dibujo ocupa el lugar de la pieza
    if p and p!='tarjeta': cor+=pieza(p,'#000',True)
    if m=='b': cor+='<rect x="51" y="51" width="70" height="70" rx="22" fill="#000"/>'
    df=f'<clipPath id="c{i}"><path d="{d}"/></clipPath><mask id="m{i}" {CAJA}>{cor}</mask>'
    atras='';cf=c
    if m=='c': # degradado del logotipo: azul abajo a la izquierda, turquesa arriba a la derecha; en color propio, el mismo color más claro
        l='#1C82A4' if not propio else '#'+''.join(f'{min(255,int(int(c[j:j+2],16)*.92+255*.08)):02X}' for j in(1,3,5))
        df+=f'<linearGradient id="d{i}" gradientUnits="userSpaceOnUse" x1="15" y1="95" x2="100" y2="0"><stop offset=".25" stop-color="{c}"/><stop offset="1" stop-color="{l}"/></linearGradient>';c=f'url(#d{i})'
    if p=='tarjeta':
        df+=f'<mask id="g{i}" {CAJA}>{FON}<path d="{d}" fill="#000" stroke="#000" stroke-width="10"/></mask>';atras=f'<g mask="url(#g{i})"><path transform="translate(12 -12)" d="{d}" fill="{c}"/></g>'
    eme='' if chico else {'a':f'<path d="{M_ORIGINAL}" fill="#fff" fill-opacity=".17"/>','b':f'<path d="{M_ORIGINAL}" fill="{PA}"/>','c':f'<path d="{M_ORIGINAL}" fill="#fff" fill-opacity=".14"/>'}[m]
    dib=f'<path d="{x}" fill="{PA}" fill-rule="evenodd"/>'
    if m=='b': extra=f'<rect x="58" y="58" width="56" height="56" rx="16" fill="{c}"/><g transform="translate(86 86) scale(.62) translate(-50 -52)">{dib}</g>';dib=''
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{"-8 -18 126 134" if m=="b" else "-8 -18 126 126"}" role="img" aria-label="{k}"><defs>{df}</defs>{atras}<g mask="url(#m{i})"><path d="{d}" fill="{c}"/><g clip-path="url(#c{i})">{eme}</g>{dib}</g>{pieza(p,c) if p and p!="tarjeta" else ""}{extra}</svg>'
    return s.replace('"-8 -18 126 134"','"-12 -18 134 134"')
if __name__=='__main__':
    os.makedirs(D+'/svg',exist_ok=True)
    for m in 'abc':
        for k in APP:
            for n,v in(('azul',0),('propio',1)): open(f'{D}/svg/{m}-{n}-{k}.svg','w').write(svg(m,k,v))
