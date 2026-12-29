# Íconos de tipos de evento de Nisa Nabani · r02, un color por evento (2026-12-29). Uso: python3 gen.py → svg/ y eventos.html
import os,json,base64,math
D=os.path.dirname(os.path.abspath(__file__));os.chdir(D);AZ,LI='#24346A','#C1D224'
TIPOS={'anuncios':'Anuncios','reunion-muestra':'Reunión/Toma de Muestra','gestion':'Sistema de Gestión','tecnicos':'Procesos técnicos','administrativos':'Procesos Administrativos','quejas':'Quejas/No Conformidades'}
# color del círculo, tono claro del acento. Para cambiar un color basta con editar esta tabla.
COL={'anuncios':('#A86A00','#FFE6B8'),'reunion-muestra':('#B02A95','#FBD3F2'),'gestion':('#0E7F5F','#B9F0DE'),'tecnicos':('#1C6FD6','#CFE4FF'),'administrativos':('#2F3645','#C6CEDF'),'quejas':('#B01E1E','#FFD0CC')}
P=lambda d,c,x='':f'<path d="{d}" fill="{c}" {x}/>'
T=lambda d,c,w,cap='round':f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="{cap}" stroke-linejoin="round"/>'
C=lambda x,y,r,c:f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
R=lambda x,y,w,h,q,c,x2='':f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{q}" fill="{c}" {x2}/>'
def dib(k,A,L,B):   # A objeto, L acento, B fondo (cortes)
    ST=lambda w:f'stroke="{B}" stroke-width="{w}" paint-order="stroke" stroke-linejoin="round"'
    if k=='anuncios': return P('M13 34 H34 L68 13 A5 5 0 0 1 75.5 17.3 V74.7 A5 5 0 0 1 68 79 L34 58 H13 A7 7 0 0 1 6 51 V41 A7 7 0 0 1 13 34 Z',A)+P('M18 64 H36 L42 86 A5 5 0 0 1 37 92 H29 A5 5 0 0 1 24 88 Z',A)+T('M87 31 A21 21 0 0 1 87 61',L,9)
    if k=='reunion-muestra': return ''.join(C(x,25,13.5,A)+P(f'M{x-23} 82 V65 A23 21 0 0 1 {x+23} 65 V82 Z',A) for x in(23,77))+P('M37 36 H63 V82 A13 13 0 0 1 37 82 Z',L,ST(11))+R(31,28,38,11,5.5,L)+R(44,43,12,18,3,B)
    if k=='gestion':
        o='';pt=lambda a,r:(50+r*math.cos(math.radians(a)),50+r*math.sin(math.radians(a)))
        for n in range(4):
            c=L if n==3 else A;a=n*90-35;e=a+50;(x,y),(u,v)=pt(a,39),pt(e,39);q=[pt(e-1,27),pt(e-1,51),pt(e+20,39)]
            o+=T(f'M{x:.1f} {y:.1f} A39 39 0 0 1 {u:.1f} {v:.1f}',c,10.5,'butt')+P('M'+' L'.join(f'{i:.1f} {j:.1f}' for i,j in q)+' Z',c,f'stroke="{c}" stroke-width="2.5" stroke-linejoin="round"')
        return o+T('M35 51 L46 62 L66 40',A,9.5)
    if k=='tecnicos': return R(29,4,20,9,3,A)+R(25,16,28,36,5,A)+R(32,54,14,8,2.5,A)+T('M55 25 C82 27 88 62 66 84',A,10.5,'butt')+R(15,67,46,9,4.5,L)+R(12,84,76,11,5.5,A)
    if k=='administrativos': return P('M6 27 A8 8 0 0 1 14 19 H34 A6 6 0 0 1 38.6 21 L46 30 H86 A8 8 0 0 1 94 38 V84 H6 Z',A)+P('M28 8 H72 A5 5 0 0 1 77 13 V70 H23 V13 A5 5 0 0 1 28 8 Z',L,ST(9))+T('M35 22 H65 M35 34 H56',B,5.5)+P('M6 50 H94 V83 A8 8 0 0 1 86 91 H14 A8 8 0 0 1 6 83 Z',A,ST(8))+R(38,65,24,8,4,B)
    return P('M15 7 H79 A11 11 0 0 1 90 18 V55 A11 11 0 0 1 79 66 H42 L23 83 A3.5 3.5 0 0 1 17 80.5 V66 H15 A11 11 0 0 1 4 55 V18 A11 11 0 0 1 15 7 Z',A)+T('M20 25 H72 M20 41 H46',B,7.5)+P('M65 41 A6 6 0 0 1 75.5 41 L97 81 A6 6 0 0 1 92 90 H48.5 A6 6 0 0 1 43.5 81 Z',L,ST(11))+T('M70.2 54 V68',B,8)+C(70.2,79.5,4.8,B)
def svg(k,m=''):
    n=TIPOS[k];cab=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="{n}"><title>{n}</title>'
    if m=='-1tinta': return cab+f'<mask id="e{k}" maskUnits="userSpaceOnUse" x="0" y="0" width="100" height="100">{dib(k,"white","white","black")}</mask><path d="M0 0 H100 V100 H0 Z" fill="currentColor" mask="url(#e{k})"/></svg>'
    e=.67 if k!='gestion' else .73
    return cab+f'<circle cx="50" cy="50" r="50" fill="{COL[k][0]}"/><g transform="translate(50 50) scale({e}) translate(-50 -50)">{dib(k,"#FFFFFF",COL[k][1],COL[k][0])}</g></svg>'
if __name__=='__main__':
    os.makedirs('svg',exist_ok=True);u=lambda s:'data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode()
    for k in TIPOS:
        for m in('','-1tinta'): open(f'svg/{k}{m}.svg','w').write(svg(k,m))
    if os.path.exists('plantilla.html'):
        ar={k:u(open(f'../areas-final/svg/{k}.svg').read()) for k in('aguas','agave','alimentos')}
        open('eventos.html','w').write(open('plantilla.html').read().replace('/*DATOS*/',f'const N={json.dumps(TIPOS,ensure_ascii=False)},G={json.dumps({k:u(svg(k)) for k in TIPOS})},H={json.dumps({k:svg(k,"-1tinta") for k in TIPOS},ensure_ascii=False)},AR={json.dumps(ar)},CO={json.dumps({k:v[0] for k,v in COL.items()})};'))
