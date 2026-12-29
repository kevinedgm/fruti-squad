# Picto · M y objeto en un solo sello, r02 (2026-12-29). Uso: python3 gen.py → svg/ y propuesta.html. Reusa ../final/gen.py sin modificarlo.
import os,json,base64,sys
D=os.path.dirname(os.path.abspath(__file__));FI=os.path.join(D,'../final/gen.py');sys.path.insert(0,os.path.dirname(FI))
ns={'__file__':FI};exec(open(FI).read().split('W=lambda f,s')[0],ns);os.chdir(D)
CU,M,BL,GR,CAJA,AZ=(ns[k] for k in('CU','M_ORIGINAL','BL','GR','CAJA','AZ'))
NO={'compras':'Suscripciones y facturación','agenda':'Agenda','farmacia':'Farmacia'}
def marco(i,defs,cu,t): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="{t}"><title>{t}</title><defs>{GR("g-"+i)}<clipPath id="c-{i}"><path d="{CU}"/></clipPath>{defs}</defs>{cu}</svg>'
T=lambda d,c,w:f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
R=lambda x,y,w,h,q,c,e='':f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{q}" fill="{c}" {e}/>'
C=lambda x,y,r,c:f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
def cuadro(k):   # A · el cuadro del logotipo, intacto, es el cuerpo del objeto
    i='cua'+k;lo=lambda x,y,s:f'<g transform="translate({x} {y}) scale({s/100})"><path d="{CU}" fill="url(#g-{i})"/><path clip-path="url(#c-{i})" d="{M}" fill="{BL}"/></g>'
    p={'compras':T('M4.500 9 H9 C12.500 9 14.500 10.500 15.200 14 L24.500 75 C25.200 79 27.500 81 31.500 81 H88',AZ,7)+C(38,93,6.5,AZ)+C(80,93,6.5,AZ)+lo(28,5,68),
       'agenda':''.join(R(x,1,10,24,5,AZ) for x in(27,63))+R(9,13.5,82,20,17,'#fff')+lo(9,17,82),
       'farmacia':R(23,3,54,17,6,AZ)+lo(13,25,74)}[k]
    return marco(i,'',p,'MedicalManik '+NO[k])
LIN='M-20 63.9 H8 C12 63.900 15 62 16.300 58 L30 12 L52 84 L77 27 L88 58 C89.500 62 92 63.900 96 63.900 H140'
def detras(k):   # B · un borde del objeto tiene la forma de la M
    i='det'+k;s,x,B={'compras':(.7,13.5,77),'agenda':(.74,11.5,78),'farmacia':(.62,17.7,70)}[k];tr=f'translate({x} {B-63.9*s:.1f}) scale({s})'
    bajo=lambda c:f'<g transform="{tr}"><path d="{LIN} V200 H-20 Z" fill="{c}" stroke="{c}" stroke-width="3" stroke-linejoin="round"/></g>'
    p={'compras':R(14,8,72,95,8,'#fff')+T('M28 21.500 H66 M28 35 H37','#000',6.5)+bajo('#000'),
       'agenda':''.join(R(q,5,10,20,5,'#fff') for q in(27,63))+R(12,15,76,95,10,'#fff')+R(12,29,76,5.5,0,'#000')+bajo('#000'),
       'farmacia':R(26,6,48,13,5,'#fff')+R(15,24,70,69,14,'#fff')+R(22,31,56,55,8,'#000')+f'<g clip-path="url(#l-{i})">{bajo("#fff")}</g>'}[k]
    ma=f'<clipPath id="l-{i}"><rect x="21" y="30" width="58" height="57" rx="8"/></clipPath><mask id="m-{i}" {CAJA}>{p}</mask>'
    return marco(i,ma,f'<path d="{CU}" fill="url(#g-{i})"/><g clip-path="url(#c-{i})"><rect x="-30" y="-30" width="160" height="160" fill="{BL}" mask="url(#m-{i})"/></g>','MedicalManik '+NO[k])
def linea(k):    # C · un solo trazo: el pulso de la M es parte del contorno
    i='lin'+k;g=f'url(#g-{i})';w=7.5
    p={'compras':T('M5 13 H12 C15 13 16.500 14.500 17.200 17.500 L28 67 C28.800 70.500 31 72 34.500 72 H83',g,w)+T('M22 40 H36 L45 15 L57 55 L69 24 L75 40 H95 L88 60',g,w)+C(39,89,6.5,g)+C(77,89,6.5,g),
       'agenda':T('M21 19 H79 A12 12 0 0 1 91 31 V80 A12 12 0 0 1 79 92 H21 A12 12 0 0 1 9 80 V31 A12 12 0 0 1 21 19 Z M31 8 V24 M69 8 V24',g,w)+T('M9 62 H28 L39 38 L51 78 L63 46 L70 62 H91',g,w),
       'farmacia':T('M27 7 H73 V21 H27 Z',g,w)+T('M24 33 H76 A9 9 0 0 1 85 42 V82 A11 11 0 0 1 74 93 H26 A11 11 0 0 1 15 82 V42 A9 9 0 0 1 24 33 Z',g,w)+T('M15 66 H31 L41 46 L51 81 L62 52 L68 66 H85',g,w)}[k]
    return marco(i,'',p,'MedicalManik '+NO[k]).replace('#4DC5D5','#2F7DB8').replace('#4AC0D3','#2F7DB8').replace('#3C9EC4','#2B74B3')
os.makedirs('svg',exist_ok=True);G={'logo':open('../final/svg/medicalmanik-logotipo.svg').read()}
for f,fn in(('cua',cuadro),('det',detras),('lin',linea)):
    for k in NO: G[f+'-'+k]=fn(k);open(f'svg/{f}-{k}.svg','w').write(G[f+'-'+k])
open('propuesta.html','w').write(open('plantilla.html').read().replace('/*DATOS*/','const G='+json.dumps({k:'data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode() for k,s in G.items()})+';'))
