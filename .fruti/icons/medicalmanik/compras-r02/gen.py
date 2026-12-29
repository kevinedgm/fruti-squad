# Ronda 2, un solo objeto por sello. Compras (paquetes, suscripciones y facturación). Uso: python3 gen.py → svg/ y propuesta.html. Reusa el dibujante de ../final/gen.py sin modificarlo.
import os,json,base64
D=os.path.dirname(os.path.abspath(__file__));FI=os.path.join(D,'../final/gen.py');import sys;sys.path.insert(0,os.path.dirname(FI))
ns={'__file__':FI};exec(open(FI).read().split('GR=lambda')[0],ns);os.chdir(D)
H='stroke="#fff" stroke-width="{}" stroke-linejoin="round"';R=lambda x,y,w,h,q,e='':f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{q}" {e}/>'
T=lambda d,w:f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def ticket(x,a,y,n=4):
    p=a/n;d=f'M{x} -12 H{x+a} V{y}'
    for i in range(n): d+=f' L{x+a-p*(i+.5):.1f} {y+9} L{x+a-p*(i+1):.1f} {y}'
    return f'<path d="{d} Z" {H.format(3)}/>'
NU={'a':[[ticket(13,74,82,3),T('M64.5 31 C62 24.5 56.5 22 50 22 C41.5 22 36 26 36 32.5 C36 40 43 41.8 50 43.5 C57.5 45.3 65 47.5 65 55 C65 62 58.5 66 50 66 C42.5 66 37 63 35 56 M50 12.5 V22 M50 66 V75.5',8.5)]],
'b':[[R(9,21,120,62,11),R(5,36,130,14,0)+R(21,62,30,9,4)]],
'c':[[T('M-4 17 H13 C16 17 18 18.5 19 21.5 L30 62 C31 65.5 33 67 36.5 67 H84',8.5)+'<path d="M21 27 H108 L92 58 H29.5 Z" stroke="#fff" stroke-width="3" stroke-linejoin="round"/><circle cx="41" cy="83" r="8.5"/><circle cx="76" cy="83" r="8.5"/>','']]}
u=lambda s:'data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode();os.makedirs('svg',exist_ok=True);G={}
for k,f in NU.items():
    ns['APPS'][k]=('Compras','');ns['F'][k]=f
    for m in('','chico','1tinta'): s=ns['svg'](k,m);open(f'svg/{k}{"-"+m if m else ""}.svg','w').write(s);G[k+m]=u(s)
for k in('expediente','agenda','farmacia','impulsa','grupos','compras'):
    for m in('','chico','1tinta'): G[k+m]=u(ns['svg'](k,m))
open('propuesta.html','w').write(open('plantilla.html').read().replace('/*DATOS*/','const G='+json.dumps(G)+';'))
