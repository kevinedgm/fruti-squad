# Picto · «El cuadro se vuelve el objeto», pulido r01 (2026-12-29). Uso: python3 gen.py → svg/ y propuesta.html. El cuadro y la M son los del logotipo, sin cambios.
import os,json,base64,sys
D=os.path.dirname(os.path.abspath(__file__));FI=os.path.join(D,'../final/gen.py');sys.path.insert(0,os.path.dirname(FI))
ns={'__file__':FI};exec(open(FI).read().split('W=lambda f,s')[0],ns);os.chdir(D)
CU,M,BL,GR=(ns[k] for k in('CU','M_ORIGINAL','BL','GR'));AZ='#234899'
H,W=4.5,7   # separación entre el cuadro y sus piezas; grosor de las piezas
# impulsa, grupos y dental: todavía no convencen; ver LEEME
NO={'expediente':'Expediente','agenda':'Agenda','compras':'Suscripciones y facturación','farmacia':'Farmacia','impulsa':'Impulsa','grupos':'Grupos','dental':'Dental','administracion':'Administración'}
T=lambda d,w=W:f'<path d="{d}" fill="none" stroke="{{A}}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
P=lambda d:f'<path d="{d}" fill="{{A}}" stroke="{{A}}" stroke-width="3" stroke-linejoin="round"/>'
R=lambda x,y,w,h,q,e='':f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{q}" fill="{{A}}" {e}/>'
C=lambda x,y,r:f'<circle cx="{x}" cy="{y}" r="{r}" fill="{{A}}"/>'
import math
# por app: (x, y, lado del cuadro, piezas). 'F…' = tapa que sigue el contorno del cuadro, separada H.
GI=lambda a,y,h:f'<g transform="rotate({a} 50 50)">{R(42.5,y,15,h,4)}</g>'
AP={'expediente':(11,19,78,'FM11 45 V17 A12 12 0 0 1 23 5 H42 C45 5 47 6 48.500 8.500 L50 11 H77 A12 12 0 0 1 89 23 V45 Z'),
'agenda':(12,23,74,'FM12 50 V25 A15 15 0 0 1 27 10 H71 A15 15 0 0 1 86 25 V50 Z|'+R(26,1.5,9.5,16,4.75)+R(62.5,1.5,9.5,16,4.75)),
'compras':(27,4,68,T('M4.500 9.500 H9 A10 10 0 0 1 19 19.500 V58 A22 22 0 0 0 41 80 H91.500')+C(41,92.5,6.5)+C(82,92.5,6.5)),
'farmacia':(14,26,72,R(27,5.5,46,16,6)),
'impulsa':(2,20,56,P('M64 27 C69 25 73 20 75.500 12.500 A2 2 0 0 1 79.500 13 V83 A2 2 0 0 1 75.500 83.500 C73 76 69 71 64 69 Z')+T('M89.500 36 A17 17 0 0 1 89.500 60')+P('M17 82 H34 L37.500 96 H20.500 Z')),
'grupos':(21,14,58,R(2,42,14.5,34,4.5)+R(83.5,42,14.5,34,4.5)+R(30,2,40,7.5,3.5)+T('M5.500 85 H94.500')),
'dental':(17,17,66,'FM17 45 V26 A19 19 0 0 1 36 6 C42 6 45 9.500 50 9.500 C55 9.500 58 6 64 6 A19 19 0 0 1 83 26 V45 Z|'+P('M21 89 H42 C41 95 37.500 98 32.500 98 C27 98 22.500 95 21 89 Z M58 89 H79 C77.500 95 73 98 67.500 98 C62.500 98 59 95 58 89 Z')),
'administracion':(18,18,64,''.join(GI(a,1.5,12) for a in(0,90,180,270))+''.join(GI(a,-3.5,11) for a in(45,135,225,315)))}
def svg(k,m=''):
    i=k+m;x,y,s,pz=AP[k];tr=f'translate({x} {y}) scale({s/100})';a={'1tinta':'currentColor','negativo':'#fff'}.get(m,AZ)
    defs=GR('g-'+i)+f'<clipPath id="c-{i}"><rect x="-.8" y="-1" width="101.6" height="102"/></clipPath>'
    if m=='1tinta': defs=f'<mask id="m-{i}"><rect width="100" height="100" fill="#fff"/><path d="{M}" fill="#000"/></mask>';cu=f'<path d="{CU}" fill="currentColor" mask="url(#m-{i})"/>'
    else: cu=f'<path d="{CU}" fill="url(#g-{i})"/>'+('' if m=='chico' else f'<path clip-path="url(#c-{i})" d="{M}" fill="{BL}"/>')
    if pz[0]=='F':
        d,_,r=pz[1:].partition('|');defs+=f'<mask id="r-{i}"><rect x="-10" y="-10" width="120" height="120" fill="#fff"/><g transform="{tr}"><path d="{CU}" fill="#000" stroke="#000" stroke-width="{2*H*100/s:.2f}"/></g></mask>'
        pz=f'<path mask="url(#r-{i})" d="{d}" fill="{{A}}"/>'+r
    if m in('1tinta','negativo') and '{V}' in pz:
        import re;h=re.search(r'<rect[^>]*\{V\}"/>',pz)[0];defs+=f'<mask id="v-{i}"><rect width="100" height="100" fill="#fff"/>{h.replace("{V}","#000")}</mask>';pz=f'<g mask="url(#v-{i})">{pz.replace(h,"")}</g>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="{NO[k]}"><title>{NO[k]}</title><defs>{defs}</defs>{pz.replace("{A}",a).replace("{V}","#fff")}<g transform="{tr}">{cu}</g></svg>'
if __name__=='__main__':
    os.makedirs('svg',exist_ok=True)
    for k in NO:
        for m in('','chico','1tinta','negativo'): open(f'svg/{k}{"-"+m if m else ""}.svg','w').write(svg(k,m))
    G={'logo':open('../final/svg/medicalmanik-logotipo.svg').read(),**{k+m:svg(k,m[1:]) for k in NO for m in('','-chico','-negativo')}}
    open('propuesta.html','w').write(open('plantilla.html').read().replace('/*DATOS*/','const G='+json.dumps({k:'data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode() for k,s in G.items()})+';'))
