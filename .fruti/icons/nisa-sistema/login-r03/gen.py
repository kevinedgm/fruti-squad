# Inicio de sesión · Nisa Nabani · r03, tres direcciones. python3 gen.py [logo.png salida.html] → login.html
# El logo no se guarda en el repositorio; en el sistema es /nisanabani/images/logo_nuevo.png
import os,sys,json,base64,math
LG,SAL=[os.path.abspath(x) for x in sys.argv[1:3]] if len(sys.argv)>2 else (None,'login.html')
os.chdir(os.path.dirname(os.path.abspath(__file__)))
i=lambda d:f'<svg class="nn-i" viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
O='<path d="M2 12s3.600-6.500 10-6.500S22 12 22 12s-3.600 6.500-10 6.500S2 12 2 12z"/><circle cx="12" cy="12" r="2.800"/>'
FORM='<form novalidate><label class="nn-campo"><span>Correo</span><input class="nn-c" name="username" type="email" autocomplete="username" spellcheck="false"></label><div class="pw"><label class="nn-campo"><span>Contraseña</span><input class="nn-c" name="password" type="password" autocomplete="current-password"></label><button class="nn-ib" type="button"></button></div><button class="nn-b principal alto">Entrar</button><a class="en" href="#">Olvidé mi contraseña</a></form>'

def trazo():
    # Curva inventada con forma de cromatograma: picos con subida rápida y cola lenta
    W,H,B=1440,760,690
    P=[(150,16,7),(262,30,8),(420,20,8),(640,250,10),(742,118,11),(818,520,12),(905,190,12),(1012,70,12),(1120,345,14),(1262,110,15),(1372,40,15)]
    def y(x): return B-sum(a*math.exp(-((x-c)/(s if x<c else s*1.55))**2/2) for c,a,s in P)-1.6*math.sin(x/9)*math.sin(x/31)
    def cam(a,b): return ' '.join(f'{"M" if x==a else "L"}{x} {y(x):.1f}' for x in range(a,b+1,2))
    def area(k,color):
        a=b=P[k][0]//2*2
        while y(a-2)>y(a) and B-y(a)>3: a-=2
        while y(b+2)>y(b) and B-y(b)>3: b+=2
        return f'<path d="{cam(a,b)} L{b} {B} L{a} {B}z" fill="{color}"/>'
    ejes=''.join(f'<path d="M{x} {B}v{12 if x%240==0 else 7}" stroke="#9AA3B8" stroke-width="1.5"/>' for x in range(0,W+1,48))
    return (f'<svg viewBox="0 0 {W} {H}" preserveAspectRatio="none"><defs><linearGradient id="az" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6F8FD6"/><stop offset="1" stop-color="#E8EDF7"/></linearGradient><linearGradient id="li" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C2D225"/><stop offset="1" stop-color="#E9F0A8"/></linearGradient></defs>'
      f'<g class="ln"><g>{area(3,"url(#az)")}{area(5,"url(#li)")}{area(8,"url(#az)")}</g><path d="M0 {B}H{W}" stroke="#DFE3EC" stroke-width="1.5"/>{ejes}'
      f'<path vector-effect="non-scaling-stroke" d="{cam(0,W)}" fill="none" stroke="#052A76" stroke-width="3" stroke-linejoin="round"/></g></svg>')

def menisco():
    # Probeta en primer plano: vidrio, líquido con menisco y graduación
    L,R,Y=130,670,470
    marcas=''
    for n in range(-3,15):
        y=40+n*62
        g=n%5==0
        marcas+=f'<path d="M{R-60} {y}h{-130 if g else -70}" stroke="#052A76" stroke-width="{5 if g else 3}" stroke-linecap="round" opacity="{.95 if g else .6}"/>'
        if g: marcas+=f'<text x="{R-212}" y="{y+17}" text-anchor="end" font-family="Google Sans Code,monospace" font-size="50" font-weight="500" fill="#052A76">{60-n*2}</text>'
    sup=f'M{L+22} {Y-34}C{L+70} {Y+22} {L+170} {Y+34} 400 {Y+34}S{R-70} {Y+22} {R-22} {Y-34}'
    return f'''<svg viewBox="0 0 800 800" preserveAspectRatio="xMidYMid slice"><defs>
<linearGradient id="fo" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F7F9FD"/><stop offset="1" stop-color="#C9D6F0"/></linearGradient>
<linearGradient id="lq" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8E9C0C"/><stop offset=".09" stop-color="#B3C31A"/><stop offset=".3" stop-color="#D3E13F"/><stop offset=".62" stop-color="#C8D82B"/><stop offset=".92" stop-color="#A9B916"/><stop offset="1" stop-color="#7F8C08"/></linearGradient>
<linearGradient id="lv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".3"/><stop offset=".35" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#5E6A00" stop-opacity=".22"/></linearGradient>
<linearGradient id="vi" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#4E6BB0" stop-opacity=".75"/><stop offset=".035" stop-color="#DCE6FA" stop-opacity=".9"/><stop offset=".06" stop-color="#7C96D2" stop-opacity=".4"/><stop offset=".16" stop-color="#fff" stop-opacity=".12"/><stop offset=".84" stop-color="#fff" stop-opacity=".08"/><stop offset=".94" stop-color="#7C96D2" stop-opacity=".35"/><stop offset=".965" stop-color="#EDF2FD" stop-opacity=".9"/><stop offset="1" stop-color="#3F5CA4" stop-opacity=".8"/></linearGradient>
<clipPath id="tu"><rect x="{L+22}" y="-400" width="{R-L-44}" height="1800"/></clipPath><filter id="bl" x="-50%" y="-10%" width="200%" height="120%"><feGaussianBlur stdDeviation="26"/></filter><filter id="b2"><feGaussianBlur stdDeviation="5"/></filter></defs>
<rect width="800" height="800" fill="url(#fo)"/><rect x="{R-30}" y="-60" width="110" height="920" fill="#5877BE" opacity=".35" filter="url(#bl)"/>
<rect x="{L}" y="-60" width="{R-L}" height="920" fill="#fff" opacity=".45"/>
<g clip-path="url(#tu)"><g class="liq">
<path d="{sup}C{R-90} {Y-14} {R-170} {Y-8} 400 {Y-8}S{L+90} {Y-14} {L+22} {Y-34}z" fill="#EAF2A0"/>
<path d="{sup}V1400H{L+22}z" fill="url(#lq)"/><path d="{sup}V1400H{L+22}z" fill="url(#lv)"/>
<path d="{sup}" fill="none" stroke="#7F8C08" stroke-width="5" opacity=".7"/><path d="{sup}" transform="translate(0 9)" fill="none" stroke="#F6FBBE" stroke-width="5" opacity=".85" filter="url(#b2)"/>
<g fill="#fff"><circle cx="245" cy="640" r="7" opacity=".55"/><circle cx="268" cy="706" r="4" opacity=".6"/><circle cx="226" cy="742" r="10" opacity=".35"/><circle cx="330" cy="590" r="4" opacity=".5"/></g></g></g>
<rect x="{L}" y="-60" width="{R-L}" height="920" fill="url(#vi)"/><rect x="{L+52}" y="-60" width="26" height="920" fill="#fff" opacity=".55" filter="url(#b2)"/><rect x="{L+92}" y="-60" width="7" height="920" fill="#fff" opacity=".45" filter="url(#b2)"/>
{marcas}</svg>'''

s=open('plantilla.html').read()
logo='<img src="data:image/png;base64,'+base64.b64encode(open(LG,'rb').read()).decode()+'" alt="Nisa Nabani">' if LG else 'Logo'
for a,b in {'/*IC*/':json.dumps({'si':i(O),'no':i(O+'<path d="M4 4l16 16"/>')}),'<!--TRAZO-->':trazo(),'<!--MENISCO-->':menisco(),'<!--LOGO-->':logo,'<!--F-->':FORM}.items():
    assert a in s,a
    s=s.replace(a,b)
F='https://fonts.googleapis.com/css2?family=Google+Sans+Code:wght@400;500;600&family=Poppins:wght@400;500;600&display=swap'
css=open('../estetica-r01/nisa.css').read()
open(SAL,'w').write(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Iniciar sesión, nueva ronda · Nisa Nabani</title><link rel="stylesheet" href="{F}"><style>{css}</style>'+s.replace('<nav','</head><body class="nisa"><nav',1)+'</body></html>')
