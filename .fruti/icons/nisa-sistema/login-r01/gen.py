# Inicio de sesión · Nisa Nabani · r01. python3 gen.py → login.html. Estilos de ../estetica-r01 (nisa.css)
import os,json
os.chdir(os.path.dirname(os.path.abspath(__file__)))
i=lambda d:f'<svg class="nn-i" viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
O='<path d="M2 12s3.600-6.500 10-6.500S22 12 22 12s-3.600 6.500-10 6.500S2 12 2 12z"/><circle cx="12" cy="12" r="2.800"/>'
IC={'si':i(O),'no':i(O+'<path d="M4 4l16 16"/>'),'al':i('<circle cx="12" cy="12" r="9"/><path d="M12 7.500v5M12 16.300v.01"/>')}
F='https://fonts.googleapis.com/css2?family=Google+Sans+Code:wght@400;500;600&family=Poppins:wght@400;500;600&display=swap'
s=open('plantilla.html').read().replace('/*IC*/',json.dumps(IC))
open('login.html','w').write(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Iniciar sesión · Nisa Nabani</title><link rel="stylesheet" href="{F}"><style>{open("../estetica-r01/nisa.css").read()}</style>'+s.replace('<main','</head><body class="nisa"><main',1)+'</body></html>')
