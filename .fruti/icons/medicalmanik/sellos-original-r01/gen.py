# Sellos originales · r01 (2026-12-28): tres construcciones con luz del logotipo + M tenue. Uso: python3 gen.py → svg/<idea>-<app>[-chico].svg y propuesta.html
import os,re,json,base64,importlib.util
D=os.path.dirname(os.path.abspath(__file__));sp=importlib.util.spec_from_file_location('fa',D+'/../sellos-familia-r01/gen.py');g=importlib.util.module_from_spec(sp);sp.loader.exec_module(g);fu=g.fu
CU=fu.CU;AIRE=8;OP=.16
p=lambda d,t='':f'<path d="{d}"{f" transform={chr(34)}{t}{chr(34)}" if t else ""}/>'
l=lambda d,w:f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
r=lambda x,y,w,h,q:f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{q}"/>'
c=lambda x,y,q:f'<circle cx="{x}" cy="{y}" r="{q}"/>'
gr=lambda t,s:f'<g transform="{t}">{s}</g>'
DI=fu.INT['dental'];BUSTO=lambda x,y,e:gr(f'translate({x} {y}) scale({e})',c(0,-13,9)+p('M0 0 C-11 0 -17 7 -17 16 C-17 18.5 -15.5 20 -13 20 H13 C15.5 20 17 18.5 17 16 C17 7 11 0 0 0 Z'))
CONO='M68 14 V74 C58 62 46 58 34 57 H28 A13 13 0 0 1 28 31 H34 C46 30 58 26 68 14 Z';MANGO='M30 62 H43 L47 78 A5 5 0 0 1 42 84 H38 A5 5 0 0 1 33 80 Z'
RX='M36 68 V32 H48 A10.5 10.5 0 0 1 48 53 H36 M48 53 L67 75 M67 55 L49 75'
# cada dibujo: lista de capas (sólido, corte, opacidad)
CAPAS={
'expediente':[(p('M24 16 H42 L50 25 H76 A8 8 0 0 1 84 33 V62 H16 V24 A8 8 0 0 1 24 16 Z'),'',.42),(r(12,37,76,48,10),BUSTO(50,64,.86),1)],
'agenda':[(r(34,14,52,58,11),'',.4),(r(14,30,58,56,12)+r(25,20,8,18,4)+r(53,20,8,18,4),r(14,45,58,5.5,0)+r(24,58,10,8,3)+r(38,58,24,8,3)+r(24,71,20,8,3),1)],
'compras':[('<path d="M30 14 H70 V60 H30 Z"/>',l('M40 25 H60',5),.42),(p('M24 40 H76 A7 7 0 0 1 83 46.5 L86 76 A9 9 0 0 1 77 86 H23 A9 9 0 0 1 14 76 L17 46.5 A7 7 0 0 1 24 40 Z'),l('M36 51 A14 14 0 0 0 64 51',6.5),1)],
'farmacia':[(r(24,14,52,14,5)+p('M28 33 H72 A8 8 0 0 1 80 41 V76 A10 10 0 0 1 70 86 H30 A10 10 0 0 1 20 76 V41 A8 8 0 0 1 28 33 Z'),'',.42),(gr('rotate(-45 50 58)',r(18,44,64,28,14)),gr('rotate(-45 50 58)',r(47,40,6,36,0)),1)],
'impulsa':[(l('M72 34 A15 15 0 0 1 72 60 M80 20 A32 32 0 0 1 80 74',8),'',.5),(p(CONO,'translate(-9 4)')+p(MANGO,'translate(-9 4)'),'',1)],
'grupos':[(p('M50 12 H76 A8 8 0 0 1 84 20 V86 H42 V20 A8 8 0 0 1 50 12 Z'),r(53,24,8,8,2.5)+r(67,24,8,8,2.5),.42),(p('M23 38 H53 A8 8 0 0 1 61 46 V86 H23 A8 8 0 0 1 15 78 V46 A8 8 0 0 1 23 38 Z'),r(25,49,9,9,3)+r(42,49,9,9,3)+p('M31 86 V74 A7 7 0 0 1 45 74 V86 Z'),1)],
'dental':[(p(DI,'translate(13 -7) rotate(9 50 50)'),'',.38),(p(DI,'translate(-7 3)'),'',1)]}
CERCA={
'expediente':[(l('M22 -10 V26 A22 22 0 0 0 66 26 V-10 M44 48 V66 A20 20 0 0 0 78 80',13)+c(80,62,20),c(80,62,8.5),1)],
'agenda':[(p('M34 30 H120 V120 H20 V44 A14 14 0 0 1 34 30 Z')+r(40,12,12,30,6)+r(76,12,12,30,6),p('M20 50 H120 V58 H20 Z')+r(34,69,15,13,4.5)+r(57,69,60,13,4.5)+r(34,89,60,13,4.5),1)],
'compras':[(p('M18 44 H82 A12 12 0 0 1 94 55 L100 120 H0 L6 55 A12 12 0 0 1 18 44 Z')+l('M27 48 V40 A23 23 0 0 1 73 40 V48',8),l('M27 58 A23 21 0 0 0 73 58',8),1)],
'farmacia':[(gr('rotate(-45 50 50)',r(-22,27,52,46,0)+r(-30,27,60,46,23)),'',1),(gr('rotate(-45 50 50)',p('M38 27 H67 A23 23 0 0 1 67 73 H38 Z')),gr('rotate(-45 50 50)',p('M46 36 H67 A14 14 0 0 1 67 64 H46 Z')),1)],
'impulsa':[(p('M60 10 V94 C46 76 24 70 -10 70 V34 C24 34 46 28 60 10 Z')+p('M12 76 H32 L36 120 H12 Z')+l('M75 37 A20 20 0 0 1 75 67',10),'',1)],
'grupos':[(p('M44 16 H82 A10 10 0 0 1 92 26 V120 H34 V26 A10 10 0 0 1 44 16 Z')+p('M18 54 H28 V120 H-10 V54 Z'),r(47,30,12,12,4)+r(67,30,12,12,4)+r(47,51,12,12,4)+r(67,51,12,12,4)+p('M53 120 V84 A10 10 0 0 1 73 84 V120 Z')+r(8,66,11,11,3.5),1)],
'dental':[(p(DI,'translate(-19 -19) scale(1.4)'),'',1)]}
ASOMA={
'expediente':[(l('M43 -16 H33 V16 A17 17 0 0 0 67 16 V-16 H57 M50 34 V58 A14.5 14.5 0 0 0 79 58 V56',10)+c(79,46,12),c(79,46,4.5),1)],
'agenda':[(r(18,-12,64,90,13)+r(31,-22,9,20,4.5)+r(60,-22,9,20,4.5),r(18,-1.5,64,5,0)+r(30,16,11,11,3.5)+r(45,16,11,11,3.5)+r(60,16,11,11,3.5)+r(30,34,11,11,3.5)+r(45,34,26,28,7)+r(30,52,11,11,3.5),1)],
'compras':[(p('M20 20 H80 A9 9 0 0 1 89 28.5 L92 74 A9 9 0 0 1 83 84 H17 A9 9 0 0 1 8 74 L11 28.5 A9 9 0 0 1 20 20 Z')+l('M30 24 V2 A20 20 0 0 1 70 2 V24',7),l('M32 42 H68 M32 60 H54',7.5),1)],
'farmacia':[(r(22,-18,56,22,7)+p('M28 11 H72 A10 10 0 0 1 82 21 V72 A12 12 0 0 1 70 84 H30 A12 12 0 0 1 18 72 V21 A10 10 0 0 1 28 11 Z'),l(RX,8).replace('d="','transform="translate(-1 -5)" d="'),1)],
'impulsa':[(p('M24 -20 H76 A14 14 0 0 1 90 -6 V52 A14 14 0 0 1 76 66 H48 L30 82 A4 4 0 0 1 23 79 V66 A14 14 0 0 1 10 52 V-6 A14 14 0 0 1 24 -20 Z'),gr('translate(8 -9) scale(.82)',p(CONO)+p(MANGO)+l('M80 34 A14 14 0 0 1 80 54',8)),1)],
'grupos':[(p('M39 -20 H61 A9 9 0 0 1 70 -11 V84 H30 V-11 A9 9 0 0 1 39 -20 Z')+p('M20 28 H80 A9 9 0 0 1 89 37 V75 A9 9 0 0 1 80 84 H20 A9 9 0 0 1 11 75 V37 A9 9 0 0 1 20 28 Z'),r(39,-10,8,8,2.5)+r(53,-10,8,8,2.5)+r(39,10,8,8,2.5)+r(53,10,8,8,2.5)+BUSTO(50,57,.98),1)],
'dental':[(p(DI,'translate(-15 -49) scale(1.3 1.42)'),'',1)]}
IDEAS={'capas':CAPAS,'cerca':CERCA,'asoma':ASOMA}
V={'capas':'0 0 100 100','cerca':'0 0 100 100','asoma':'-14 -26 128 128'}
def svg(j,k,eme=True,dib=True):
    cs=IDEAS[j][k];i=f'{j[0:2]}{k}{int(eme)}';caja='maskUnits="userSpaceOnUse" x="-30" y="-30" width="160" height="160"';todo='<rect x="-30" y="-30" width="160" height="160" fill="%s"/>'
    neg=lambda s:s.replace('#fff','#000');df=g.grad('g'+i,g.APPS)+f'<clipPath id="c{i}"><path d="{CU}"/></clipPath>';o='';f=''
    for n,(s,q,a) in enumerate(cs):
        sig=cs[n+1][0] if j=='capas' and n+1<len(cs) and cs[n+1][2]==1 else ''   # aire entre la capa de atrás y la de enfrente
        if sig: q+=f'<g stroke="#000" stroke-width="7">{re.sub("#fff","#000",sig)}</g>'
        df+=f'<mask id="o{i}{n}" {caja}><g fill="#fff">{s}</g><g fill="#000">{neg(q)}</g></mask>';o+=f'<path d="{CU}" fill="#F8FAFD" fill-opacity="{a}" mask="url(#o{i}{n})"/>'
        if j=='asoma': f+=f'<g mask="url(#x{i})"><g mask="url(#o{i}{n})"><rect x="-30" y="-30" width="160" height="160" fill="{g.PZ}"/></g></g>'
    if j=='asoma': df+=f'<mask id="x{i}" {caja}>{todo%"#fff"}<path d="{CU}" fill="#000"/></mask>'
    m=''
    if eme:
        h=re.sub(r'stroke-width="([\d.]+)"',lambda z:f'stroke-width="{float(z[1])+AIRE}"',neg(''.join(s for s,_,_ in cs)))
        df+=f'<mask id="h{i}" {caja}>{todo%"#fff"}<g fill="#000" stroke="#000" stroke-width="{AIRE}">{h}</g></mask>';m=f'<g clip-path="url(#c{i})"><path mask="url(#h{i})" d="{fu.M_ORIGINAL}" fill="#fff" fill-opacity="{OP}"/></g>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{V[j]}" role="img" aria-label="{k}"><defs>{df}</defs><path d="{CU}" fill="url(#g{i})"/>{m}{o if dib else ""}{f}</svg>'
u=lambda s:'data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode()
if __name__=='__main__':
    os.makedirs(D+'/svg',exist_ok=True)
    for j in IDEAS:
        for k in CAPAS: open(f'{D}/svg/{j}-{k}.svg','w').write(svg(j,k));open(f'{D}/svg/{j}-{k}-chico.svg','w').write(svg(j,k,False))
    if os.path.exists(D+'/plantilla.html'):
        G={j:{k:[u(svg(j,k)),u(svg(j,k,False))] for k in CAPAS} for j in IDEAS};open(D+'/propuesta.html','w').write(open(D+'/plantilla.html').read().replace('/*DATOS*/',f'const MA="{u(g.madre())}",G='+json.dumps(G)+';'))
