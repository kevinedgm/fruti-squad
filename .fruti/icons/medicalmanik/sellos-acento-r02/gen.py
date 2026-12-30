# Acento de color en las piezas que rodean al cuadro. El cuadro y la M salen tal cual de ../final/svg. python3 gen.py → svg/ y propuesta.html
import json,re
AZ='#234899';CI='#009BB0';CC='#3ECEDD'  # manual de marca: azul MedicalManik · acento gráfico de las apps (fondo claro) · cian primario (fondo oscuro)
A=[('expediente','Expediente'),('agenda','Agenda'),('compras','Suscripciones y facturación'),('farmacia','Farmacia'),('impulsa','Impulsa'),('grupos','Grupos'),('dental','Dental'),('administracion','Administración')]
DET={'expediente':[0],'agenda':[1,2],'compras':[1,2],'farmacia':[0],'impulsa':[1],'grupos':[1,2,3,4],'dental':[1],'administracion':[4,5,6,7]}
DIENTE=['M28 96 C19 96 18.5 78 16 66 C13 52 5 45 5 30 C5 15 14 4 29 4 C39 4 43 9.5 50 9.5 C57 9.5 61 4 71 4 C86 4 95 15 95 30 C95 45 87 52 84 66 C81.5 78 81 96 72 96','M72 96 C62 96 64 73 50 73 C36 73 38 96 28 96']
def sello(k,c,todo,m='',b=AZ):
    s=open(f'../sellos-azul-solido-archivo/svg/{k}{m}.svg').read();i=s.index('</defs>')+7;j=s.rindex('<g transform="translate(');cab,pz,logo=s[:i],s[i:j],s[j:]
    e=re.findall(r'<g transform="rotate.*?</g>|<(?:path|rect|circle)[^>]*/>',pz);assert ''.join(e)==pz
    if k=='dental' and not todo:
        q=re.sub(r' d="[^"]+"',' d="@"',e[0]);e=[q.replace('@',d) for d in DIENTE]
        e[1]=e[1].replace('stroke-linecap="round"','stroke-linecap="butt"')
    e=[x.replace(b,c) if todo or n in DET[k] else x for n,x in enumerate(e)]
    return cab+''.join(e)+logo
O=[('pieza','Todo el objeto en cian','Azul es MedicalManik; cian es la aplicación.',CI,1),('detalle','Solo un detalle en cian','El objeto sigue en azul y una parte lleva el acento. En Expediente y Farmacia es la misma pieza que en la opción 1.',CI,0)]
D={}
for o,_,_,c,t in O:
    for k,_ in A:
        D[o+'-'+k]=sello(k,c,t);D[o+'-blanco-'+k]=sello(k,CC,t,'-blanco','#fff')
        for n in(o+'-'+k,o+'-blanco-'+k): open(f'svg/{n}.svg','w').write(D[n])
import base64
L='data:image/svg+xml;base64,'+base64.b64encode(open('../final/svg/medicalmanik-logotipo.svg','rb').read()).decode()
if __name__=='__main__': open('propuesta.html','w').write(open('plantilla.html').read().replace('/*LOGO*/',L).replace('/*DATOS*/',f'const A={json.dumps(A,ensure_ascii=False)},O={json.dumps(O,ensure_ascii=False)},D={json.dumps(D,ensure_ascii=False)};\n'+open('../sellos-animados-r01/mueve.js').read()))
