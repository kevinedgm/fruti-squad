# ¿Integrar el objeto de cada app en la M de MedicalManik? r01 (2026-12-29). Uso: python3 gen.py → svg/ y propuesta.html. Reusa ../final/gen.py sin modificarlo.
import os,json,base64,sys
D=os.path.dirname(os.path.abspath(__file__));FI=os.path.join(D,'../final/gen.py');sys.path.insert(0,os.path.dirname(FI))
ns={'__file__':FI};exec(open(FI).read().split('W=lambda f,s')[0],ns);os.chdir(D)
CU,M,BL,GR,CAJA=(ns[k] for k in('CU','M_ORIGINAL','BL','GR','CAJA'))
AP=('compras','agenda','farmacia');NO={'compras':'Suscripciones y facturación','agenda':'Agenda','farmacia':'Farmacia'}
def marco(i,defs,cu,t): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="{t}"><title>{t}</title><defs>{GR("g-"+i)}<clipPath id="c-{i}"><path d="{CU}"/></clipPath>{defs}</defs>{cu}</svg>'
fondo=lambda i:f'<path d="{CU}" fill="url(#g-{i})"/>'
def insignia(k):   # la M intacta y el sello chico de la app en la esquina
    i='ins'+k;s=ns['svg'](k,'chico').replace('<svg ','<svg x="52" y="52" width="48" height="48" ',1).replace(' role="img"','')
    return marco(i,'',fondo(i)+f'<path clip-path="url(#c-{i})" d="{M}" fill="{BL}"/><g transform="translate(52 52) scale(.48)"><path d="{CU}" fill="#fff" stroke="#fff" stroke-width="14"/></g>{s}','MedicalManik '+NO[k])
MM=lambda x,y,e:f'<path d="{M0}" transform="translate({x} {y}) scale({e})" fill="#000" stroke="#000" stroke-width="2.5"/>'
import re
M0=re.sub(r'L 98\.74 70\.67.*$','L 101 70.67 C 102.9 70.67 104.4 69.14 104.4 67.25 L 104.4 66.2 C 104.4 64.3 102.9 62.83 101 62.83 Z',M);assert M0!=M  # la M termina en punta redonda, no se sale del objeto
DEN={'compras':('<path d="M-4 15 H11 C14 15 16 16.500 17 19.500 L27 66 C28 69.500 30 71 33.500 71 H86" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><path d="M17 20 H108 L95 64 H27.500 Z" stroke="#fff" stroke-width="3" stroke-linejoin="round" fill="#fff"/><circle cx="39" cy="86" r="8" fill="#fff"/><circle cx="77" cy="86" r="8" fill="#fff"/>',(33.5,19,.47)),
'agenda':('<path d="M16 26 H84 A8 8 0 0 1 92 34 V86 A8 8 0 0 1 84 94 H16 A8 8 0 0 1 8 86 V34 A8 8 0 0 1 16 26 Z" fill="#fff"/><path d="M30 12 V30 M70 12 V30" stroke="#fff" stroke-width="10" stroke-linecap="round"/><rect x="8" y="38" width="84" height="5" fill="#000"/>',(26,44.5,.47)),
'farmacia':('<g transform="rotate(-45 50 50)"><rect x="-8" y="25" width="116" height="50" rx="25" fill="#fff"/><rect x="77" y="25" width="5" height="50" fill="#000"/></g>',(17.5,36,.42))}
filo=lambda i:f'<path clip-path="url(#c-{i})" d="{CU}" fill="none" stroke="url(#g-{i})" stroke-width="7"/>'
def dentro(k):     # el objeto grande con la M calada
    i='den'+k;o,(x,y,e)=DEN[k];return marco(i,f'<mask id="m-{i}" {CAJA}>{o}{MM(x,y,e)}</mask>',fondo(i)+f'<g clip-path="url(#c-{i})"><rect x="-30" y="-30" width="160" height="160" fill="{BL}" mask="url(#m-{i})"/></g>'+filo(i),'MedicalManik '+NO[k])
def esla():        # la M hace de canasta
    i='esla';return marco(i,f'<clipPath id="z-{i}"><path d="M21 14 H110 L96 72 H34 Z"/></clipPath>',fondo(i)+f'<g clip-path="url(#c-{i})"><g transform="translate(22 14) scale(.62)"><g clip-path="url(#w-{i})"><path d="{M}" fill="{BL}"/></g></g><path d="M-4 17 H9 C13 17 15 18.500 16 22 L27 69 C28 73 30.500 75 35 75 H86" fill="none" stroke="{BL}" stroke-width="7.500" stroke-linecap="round" stroke-linejoin="round"/><circle cx="42" cy="88" r="7" fill="{BL}"/><circle cx="76" cy="88" r="7" fill="{BL}"/></g>'.replace(f' clip-path="url(#w-{i})"','')+filo(i),'MedicalManik '+NO['compras'])
os.makedirs('svg',exist_ok=True);G={}
for k in AP: G['ins-'+k]=insignia(k);G['den-'+k]=dentro(k)
G['esla-compras']=esla();G['madre']=ns['madre']();LO=open('../final/svg/medicalmanik-logotipo.svg').read();G['logo']=LO
for k,s in G.items(): open(f'svg/{k}.svg','w').write(s) if k not in('madre','logo') else None
if os.path.exists('plantilla.html'): open('propuesta.html','w').write(open('plantilla.html').read().replace('/*DATOS*/','const G='+json.dumps({k:'data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode() for k,s in G.items()})+';'))
