# Tres propuestas para el sello de Compras (paquetes, suscripciones y facturación). Uso: python3 gen.py → svg/ y propuesta.html. Reusa el dibujante de ../final/gen.py sin modificarlo.
import os,json,base64
D=os.path.dirname(os.path.abspath(__file__));FI=os.path.join(D,'../final/gen.py');import sys;sys.path.insert(0,os.path.dirname(FI))
ns={'__file__':FI};exec(open(FI).read().split('GR=lambda')[0],ns);os.chdir(D)
H='stroke="#fff" stroke-width="{}" stroke-linejoin="round"';R=lambda x,y,w,h,q,e='':f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{q}" {e}/>'
T=lambda d,w:f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def ticket(x,a,y,n=4):
    p=a/n;d=f'M{x} -12 H{x+a} V{y}'
    for i in range(n): d+=f' L{x+a-p*(i+.5):.1f} {y+9} L{x+a-p*(i+1):.1f} {y}'
    return f'<path d="{d} Z" {H.format(3)}/>'
tar=(40,43,90,40,10)
NU={'a':[[ticket(8,60,84),T('M23 17 H54 M23 32 H42',7.5)+R(*tar,H.format(11))],[R(*tar),R(40,53,90,9,0)+R(50,69,18,6.5,3)]],
'b':[[R(20,9,62,50,9),R(10,21,82,9,0)+R(8,41,104,70,13,H.format(11))],[R(8,41,104,70,13),R(60,57,60,25,12.5)],[R(68,63.5,12,12,6),'']],
'c':[[ticket(8,62,84),T('M23 17 H56 M23 32 H48 M23 47 H34',7.5)+f'<circle cx="67" cy="62" r="27" {H.format(11)}/>'],['<circle cx="67" cy="62" r="27"/>',T('M53.5 58 A14.5 14.5 0 0 1 79 53.5 M80.5 66 A14.5 14.5 0 0 1 55 70.5',6)+'<path d="M83.5 45 V59 H69.5 Z M50.5 79 V65 H64.5 Z"/>']]}
u=lambda s:'data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode();os.makedirs('svg',exist_ok=True);G={}
for k,f in NU.items():
    ns['APPS'][k]=('Compras','');ns['F'][k]=f
    for m in('','chico','1tinta'): s=ns['svg'](k,m);open(f'svg/{k}{"-"+m if m else ""}.svg','w').write(s);G[k+m]=u(s)
for k in('expediente','agenda','farmacia','impulsa','grupos','compras'):
    for m in('','chico','1tinta'): G[k+m]=u(ns['svg'](k,m))
open('propuesta.html','w').write(open('plantilla.html').read().replace('/*DATOS*/','const G='+json.dumps(G)+';'))
