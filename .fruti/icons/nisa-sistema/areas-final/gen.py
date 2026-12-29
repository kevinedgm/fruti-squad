# Sellos finales de las áreas de Nisa Nabani · «Primer plano» (aprobado 2026-12-29). Uso: python3 gen.py && node png.cjs
import os,json,base64
D=os.path.dirname(os.path.abspath(__file__));os.chdir(D);W='#FFFFFF'
CU='M21 0 H79 A21 21 0 0 1 100 21 V79 A21 21 0 0 1 79 100 H21 A21 21 0 0 1 0 79 V21 A21 21 0 0 1 21 0 Z'
AREAS={'aguas':('Aguas','Aguas','#0C8CB7','#075F7F','#A9E3F5','#00B4D8'),'bebidas':('Bebidas alcohólicas','Bebidas','#3D67AE','#264682','#BDD0F2','#3D67AE'),'alimentos':('Alimentos','Alimentos','#CE5708','#963C00','#FFD3A6','#F48C06'),'suelos':('Suelos','Agrícolas','#553739','#38221F','#DDB88F','#553739')}
P=lambda d,c,x='':f'<path d="{d}" fill="{c}" {x}/>'
T=lambda d,c,w:f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
C=lambda x,y,r,c:f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
R=lambda x,y,w,h,q,c:f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{q}" fill="{c}"/>'
def dib(k,b,o,c,ch,i):
    if k=='aguas': return R(17,7,46,11,5.5,W)+R(35,14,10,20,0,W)+P('M-10 32 H52 C73 32 83 42 83 57 V63 H61 V59 C61 55 58 53 54 53 H-10 Z',W)+R(57,59,30,8,4,W)+(P('M72 69 C72 69 83 80 83 87 A11 10 0 0 1 61 87 C61 80 72 69 72 69 Z',c) if ch else P('M72 71 C72 71 81 81 81 87 A9 9 0 0 1 63 87 C63 81 72 71 72 71 Z',c))
    if k=='bebidas': return P('M25 7 A3 3 0 0 1 28 4 H40 A3 3 0 0 1 43 7 V24 C43 33 56 37 56 51 V110 H12 V51 C12 37 25 33 25 24 Z',W)+('' if ch else R(12,60,44,20,0,c))+P('M46 45 H92 L87 88 A7 7 0 0 1 80 94 H58 A7 7 0 0 1 51 88 Z',W,f'stroke="{b}" stroke-width="{12 if ch else 10}" paint-order="stroke"')+P('M53.5 62 C60 58 65 58 70 62 S79 65 84.7 62 L82 85 A4 4 0 0 1 78 88 H60 A4 4 0 0 1 56 85 Z',c)
    if k=='alimentos': return P('M6 45 L62 13 A6 6 0 0 1 67 12.5 C83 17 93 30 95 45 Z',c)+f'<clipPath id="q{i}"><rect x="5" y="51" width="90" height="38" rx="5"/></clipPath><g clip-path="url(#q{i})">{R(5,51,90,38,0,W)}{C(29,72,9.5 if ch else 8.5,b)}{C(76 if not ch else 71,78 if not ch else 71,10 if not ch else 11,b)}{"" if ch else C(56,60,5.5,b)+C(50,90,7,b)}</g>'+(C(68,32,6.5,b) if ch else C(62,31,5,b)+C(79,37,3.5,b))
    if k=='suelos': return P('M-5 62 C12 54 26 54 42 61 S78 70 105 60 V110 H-5 Z',c)+P('M-5 86 C14 79 30 80 46 86 S80 92 105 84 V110 H-5 Z',o)+('' if ch else C(20,73,3,b)+C(82,77,3.4,b)+C(14,66,2,b)+C(90,69,2,b))+f'<g transform="translate(0 4) rotate(14 50 50) translate(3 3.5) scale(.94)"><g stroke="{b}" stroke-width="{10 if ch else 8}" paint-order="stroke" stroke-linejoin="round">{P("M45.5 16 H54.5 V46 H66 A5 5 0 0 1 71 51 V66 C71 78 61 85 50 91 C39 85 29 78 29 66 V51 A5 5 0 0 1 34 46 H45.5 Z",W)}</g>{T("M36 9 H64",W,9.5)}{"" if ch else T("M50 58 V75",b,5)}</g>'
def svg(k,m=''):
    n,_,b,o,c,_=AREAS[k];i=f'{k}{m}';cab=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="{n}"><title>{n}</title><defs><clipPath id="c{i}"><path d="{CU}"/></clipPath>'
    filo=lambda x:f'<path clip-path="url(#c{i})" d="{CU}" fill="none" stroke="{x}" stroke-width="7"/>'
    if m=='-1tinta':   # dibujo calado: transparente donde va el objeto
        s=dib(k,'white','white','white' if k=='bebidas' else 'black',True,i).replace(W,'black')
        return cab+f'<mask id="k{i}" maskUnits="userSpaceOnUse" x="-10" y="-10" width="120" height="120">{P(CU,"white")}{s}</mask></defs><path d="{CU}" fill="currentColor" mask="url(#k{i})"/>{filo("currentColor")}</svg>'
    return cab+f'</defs>{P(CU,b)}<g clip-path="url(#c{i})">{dib(k,b,o,c,m=="-chico",i)}</g>{filo(b)}</svg>'
def L(h): c=[int(h[i:i+2],16)/255 for i in(1,3,5)];c=[x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c];return .2126*c[0]+.7152*c[1]+.0722*c[2]
os.makedirs('svg',exist_ok=True)
for k in AREAS:
    for m in('','-chico','-1tinta'): open(f'svg/{k}{m}.svg','w').write(svg(k,m))
json.dump({k:{'nombre':n,'division_manual':d,'color':b,'oscuro':o,'claro':c,'color_manual':q,'contraste_blanco':round(1.05/(L(b)+.05),2)} for k,(n,d,b,o,c,q) in AREAS.items()},open('tema.json','w'),ensure_ascii=False,indent=2)
u=lambda s:'data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode()
im=lambda k,z,m='':f'<img src="{u(svg(k,m or ("-chico" if z<=24 else "")))}" width="{z}" height="{z}" alt="">'
N=lambda k:AREAS[k][0]
M=[('aguas','Agua de pozo','A-0147'),('bebidas','Mezcal joven','B-0088'),('alimentos','Queso fresco','C-0152'),('suelos','Parcela norte','S-0031')]
open('areas.html','w').write(f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Sellos finales de las áreas · Nisa Nabani</title><link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..800&display=swap" rel="stylesheet"><style>
:root{{color-scheme:light;--az:#24346A}}*{{box-sizing:border-box}}body{{margin:0;background:#F5F6F9;color:#1B2340;font:400 16px/25px Archivo,system-ui,sans-serif}}main{{max-width:1060px;margin:auto;padding:44px 16px 72px;display:grid;gap:44px;grid-template-columns:minmax(0,1fr)}}h1,h2,p,ul{{margin:0;padding:0}}ul{{list-style:none}}h1,h2,.n{{font-stretch:118%;font-weight:750;line-height:1.15;color:var(--az)}}h1{{font-size:clamp(28px,5vw,40px)}}h2{{font-size:22px}}p,small{{color:#474F6B}}small{{font-size:14.5px;line-height:20px;display:block}}img,svg{{display:block;flex:none}}section{{display:grid;gap:14px;grid-template-columns:minmax(0,1fr)}}.c{{background:#fff;border:1px solid #DADEE8;border-radius:16px;padding:32px}}
.g{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:30px 14px}}.g li{{display:grid;justify-items:center;align-content:start;gap:14px;text-align:center}}.g img{{width:min(168px,100%);height:auto}}.g .n{{font-size:19px}}.l li{{display:flex;align-items:center;gap:14px;padding:14px 0;border-top:1px solid #DADEE8}}.l li:first-child{{border:0;padding-top:0}}.l li:last-child{{padding-bottom:0}}.l .n{{font-size:18px}}.l code{{margin-left:auto;font:500 15px Archivo;color:#474F6B;white-space:nowrap}}.f{{display:flex;flex-wrap:wrap;gap:18px 36px;align-items:center}}.f div{{display:flex;flex-wrap:wrap;gap:12px;align-items:center}}.d{{display:grid;grid-template-columns:1fr 1fr;gap:14px}}.d svg{{width:56px;height:56px}}.d .c{{display:flex;flex-wrap:wrap;gap:14px;padding:24px}}@media(max-width:680px){{.g{{grid-template-columns:repeat(2,minmax(0,1fr))}}.d{{grid-template-columns:1fr}}.c{{padding:24px 16px}}}}
</style></head><body><main><h1>Sellos finales de las áreas</h1><section><ul class="c g">{''.join(f'<li>{im(k,168)}<span class="n">{N(k)}</span></li>' for k in AREAS)}</ul></section>
<section><h2>En una lista de muestras</h2><ul class="c l">{''.join(f'<li>{im(k,48)}<div><span class="n">{t}</span><small>{N(k)}</small></div><code>{f}</code></li>' for k,t,f in M)}</ul></section>
<section><h2>Tamaños: 64, 48, 32, 24 y 16 px</h2><div class="c f">{''.join('<div>'+''.join(im(k,z) for k in AREAS)+'</div>' for z in(64,48,32,24,16))}</div></section>
<section><h2>A una tinta</h2><div class="d"><div class="c" style="color:#24346A">{''.join(svg(k,'-1tinta') for k in AREAS)}</div><div class="c" style="background:#24346A;color:#fff">{''.join(svg(k,'-1tinta').replace(k+'-1tinta',k+'-1b') for k in AREAS)}</div></div></section></main></body></html>''')
