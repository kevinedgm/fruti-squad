# Inicio de sesión · Nisa Nabani · r02, tres direcciones. python3 gen.py [logo.png salida.html] → login.html
# El logo no se guarda en el repositorio; en el sistema es /nisanabani/images/logo_nuevo.png
import os,sys,json,base64,math
LG,SAL=[os.path.abspath(x) for x in sys.argv[1:3]] if len(sys.argv)>2 else (None,'login.html')
os.chdir(os.path.dirname(os.path.abspath(__file__)))
i=lambda d:f'<svg class="nn-i" viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
O='<path d="M2 12s3.600-6.500 10-6.500S22 12 22 12s-3.600 6.500-10 6.500S2 12 2 12z"/><circle cx="12" cy="12" r="2.800"/>'
u=lambda c,n:'data:image/svg+xml;base64,'+base64.b64encode(open(f'../{c}/svg/{n}.svg','rb').read()).decode()
M,Z='modulos-r01','secciones-r01'
G=[[(Z,'barrel'),(M,'calidad'),(Z,'beaker'),(Z,'bitacora-suelos'),(M,'versiones')],
   [(M,'reportes'),(Z,'bitacora-aguas'),(M,'bebidas'),(Z,'clipboard-list'),(Z,'boxes'),(M,'cobranza')],
   [(Z,'agave'),(M,'muestras'),(M,'aguas-alimentos'),(Z,'chart-scatter'),(M,'administracion')],
   [(M,'catalogos'),(Z,'bitacora-bebidas'),(Z,'recepcion-muestras'),(Z,'bitacora-alimentos'),(M,'compras'),(Z,'bookmark')],
   [(Z,'agenda-avisos'),(Z,'file-pen-line'),(M,'clientes'),(Z,'banknote-check'),(Z,'contact')]]
mu=''.join('<div>'+''.join(f'<span><img src="{u(*x)}" alt=""></span>' for x in c)+'</div>' for c in G)
FORM='<form novalidate><label class="nn-campo"><span>Correo</span><input class="nn-c" name="username" type="email" autocomplete="username" spellcheck="false"></label><div class="pw"><label class="nn-campo"><span>Contraseña</span><input class="nn-c" name="password" type="password" autocomplete="current-password"></label><button class="nn-ib" type="button"></button></div><button class="nn-b principal alto">Entrar</button><a class="en" href="#">Olvidé mi contraseña</a></form>'
def ola(fill,amp,linea=''):
    W=2400;p=' '.join(f'L{x} {55+amp*math.sin(x/W*4*math.pi):.1f}' for x in range(0,W+1,20))
    borde=f'<path d="M{p[1:]}" fill="none" stroke="{linea}" stroke-width="3" vector-effect="non-scaling-stroke"/>' if linea else ''
    return f'<svg viewBox="0 0 {W} 110" preserveAspectRatio="none"><path d="M0 110 {p} L{W} 110z" fill="{fill}"/>{borde}</svg><i style="background:{fill}"></i>'
s=open('plantilla.html').read()
s=s.replace('<!--LOGO-->','<img src="data:image/png;base64,'+base64.b64encode(open(LG,'rb').read()).decode()+'" alt="Nisa Nabani">' if LG else 'Logo')
for a,b in {'/*IC*/':json.dumps({'si':i(O),'no':i(O+'<path d="M4 4l16 16"/>')}),'/*PL*/':u(M,'muestras'),'<!--MU-->':mu,'<!--OLA1-->':ola('#1B4BAF',30),'<!--OLA2-->':ola('#3B6FD6',22,'#C2D225'),'<!--F-->':FORM}.items():
    assert a in s,a
    s=s.replace(a,b)
F='https://fonts.googleapis.com/css2?family=Google+Sans+Code:wght@400;500;600&family=Poppins:wght@400;500;600&display=swap'
css=open('../estetica-r01/nisa.css').read()
open(SAL,'w').write(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Iniciar sesión, tres propuestas · Nisa Nabani</title><link rel="stylesheet" href="{F}"><style>{css}</style>'+s.replace('<nav','</head><body class="nisa"><nav',1)+'</body></html>')
