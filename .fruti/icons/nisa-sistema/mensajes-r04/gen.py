# Diálogos de mensaje · Nisa Nabani · r04, señal al centro compacta. python3 gen.py → mensajes.html
import os,json,math
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def sello(n=10,R=46,o=2.8):
    p=[(50+(R+o*math.cos(n*a))*math.sin(a),50-(R+o*math.cos(n*a))*math.cos(a)) for a in (2*math.pi*k/120 for k in range(120))]
    return 'M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in p)+'Z'
# Cada tipo tiene silueta propia: se distingue sin el color
CIR='M50 3a47 47 0 1 0 0 94a47 47 0 0 0 0-94Z'
F={'exito':sello(),
 'pregunta':'M20 4H80A16 16 0 0 1 96 20V64A16 16 0 0 1 80 80H56L36 97V80H20A16 16 0 0 1 4 64V20A16 16 0 0 1 20 4Z',
 'info':CIR,'reloj':CIR,'fin':CIR,
 'alerta':'M40.500 9.500Q50-5 59.500 9.500L96 76Q103 94 84 94H16Q-3 94 4 76Z',
 'error':'M34 3H66A8 8 0 0 1 71.700 5.300L94.700 28.300A8 8 0 0 1 97 34V66A8 8 0 0 1 94.700 71.700L71.700 94.700A8 8 0 0 1 66 97H34A8 8 0 0 1 28.300 94.700L5.300 71.700A8 8 0 0 1 3 66V34A8 8 0 0 1 5.300 28.300L28.300 5.300A8 8 0 0 1 34 3Z'}
L={'exito':['M31 51L44.500 64.500L70 37'],'pregunta':['M38 32A12 12 0 1 1 54 41Q50 43 50 49','M50 62v.1'],'info':['M50 47V72','M50 29v.1'],'reloj':['M50 25V52L67 62'],
 'fin':['M25 25L75 75'],'alerta':['M50 33V57','M50 74v.1'],'error':['M36 36L64 64','M64 36L36 64']}
def senal(k):
    t=' transform="translate(9 5)"'
    return f'<svg viewBox="0 0 100 100" aria-hidden="true"><path class="som" d="{F[k]}"{t}/><path class="f" d="{F[k]}" stroke-linejoin="round"/>'+''.join(f'<path class="l" pathLength="1" d="{d}"/>' for d in L[k])+'</svg>'
n=lambda t:f'<span class="n">{t}</span>'
M=[dict(tipo='exito',s='exito',uso='Éxito',titulo='Informe enviado',texto=f'El informe de {n("EJ-0117")} se envió a contacto@ejemplo.com.',no='Ver informe',si='Listo'),
 dict(tipo='azul',s='pregunta',uso='Confirmación',titulo='¿Dar visto bueno?',texto=f'La bitácora {n("90118")} quedará firmada con tu nombre. Para corregirla habrá que reabrirla.',no='Cancelar',si='Dar visto bueno'),
 dict(tipo='alerta',s='alerta',uso='Advertencia',titulo='Faltan 2 muestras por capturar',texto=f'{n("EJ-0118")} y {n("EJ-0121")} no tienen resultados. Si continúas, el informe saldrá sin ellas.',no='Continuar sin ellas',si='Capturar'),
 dict(tipo='error',s='error',uso='Error',titulo='No se pudo enviar el informe',texto='El servidor de correo no respondió. El informe sigue guardado.',no='Cerrar',si='Reintentar'),
 dict(tipo='fin',s='fin',uso='Acción irreversible',titulo='¿Cancelar la muestra?',clave='No se puede deshacer.',texto=f'{n("EJ-0116")} pasará a Cancelada y dejará de procesarse.',no='Conservar',si='Cancelar muestra',foco='no'),
 dict(tipo='azul',s='info',uso='Información',titulo='La bitácora está en uso',texto='Ana R. la está editando. Puedes verla, pero no hacer cambios.',no='Cerrar',si='Ver bitácora'),
 dict(tipo='azul',s='reloj',uso='Sesión por cerrarse',titulo='¿Sigues ahí?',texto='Tu sesión se cerrará en <span class="n" data-seg>1:00</span>. Lo que capturaste está guardado.',no='Cerrar sesión',si='Seguir trabajando')]
for m in M: m['senal']=senal(m.pop('s'))
U='https://fonts.googleapis.com/css2?family=Google+Sans+Code:wght@400;500;600&family=Poppins:wght@400;500;600&display=swap'
s=open('plantilla.html').read().replace('/*MENSAJES*/',json.dumps(M,ensure_ascii=False))
css=open('../estetica-r01/nisa.css').read()
open('mensajes.html','w').write(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Diálogos de mensaje · Nisa Nabani</title><link rel="stylesheet" href="{U}"><style>{css}</style>'+s.replace('<div class="barra"','</head><body class="nisa"><div class="barra"',1)+'</body></html>')
# Para el sistema: señales sueltas con su color (svg/) y los textos (mensajes.json)
CO={'exito':('#1E7A43','#8CCB9B','#fff'),'azul':('#0A3690','#9DB2EA','#fff'),'alerta':('#F4B61A','#E0A100','#3A2900'),'error':('#B42318','#F0A39B','#fff'),'fin':('#B42318','#F0A39B','#fff')}
NO={'exito':'exito','pregunta':'confirmacion','alerta':'advertencia','error':'error','fin':'irreversible','info':'informacion','reloj':'sesion'}
os.makedirs('svg',exist_ok=True);SA=[]
for m,k in zip(M,('exito','pregunta','alerta','error','fin','info','reloj')):
    c,d,g=CO[m['tipo']]
    v=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" style="overflow:visible" width="64" height="64" aria-hidden="true" focusable="false"><path d="{F[k]}" transform="translate(9 5)" fill="{d}"/><path d="{F[k]}" fill="{c}"/>'+''.join(f'<path class="nn-trazo" pathLength="1" d="{x}" fill="none" stroke="{g}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>' for x in L[k])+'</svg>'
    open(f'svg/{NO[k]}.svg','w').write(v);SA.append({**{a:b for a,b in m.items() if a!='senal'},'senal':NO[k]})
json.dump(SA,open('mensajes.json','w'),ensure_ascii=False,indent=1)
