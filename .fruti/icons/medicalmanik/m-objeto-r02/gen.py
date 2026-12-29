# Los ocho sellos en azul sólido (2026-12-29). Formas de ../m-objeto-r01, con Grupos y Dental nuevos. Uso: python3 gen.py → svg/ y propuesta.html
import os,json,base64,importlib.util
D=os.path.dirname(os.path.abspath(__file__));s=importlib.util.spec_from_file_location('o',os.path.join(D,'../m-objeto-r01/gen.py'));o=importlib.util.module_from_spec(s);s.loader.exec_module(o);os.chdir(D)
T,P,C=o.T,o.P,o.C
# equipo: tres cabezas y los hombros de los lados; el cuadro es la persona del centro
o.AP['grupos']=(20,34,60,C(50,16,13.5)+C(16,26,9.5)+C(84,26,9.5)+P('M14 42.500 V92.500 H9 A5 5 0 0 1 4 87.500 V54 A12 12 0 0 1 14 42.500 Z')+P('M86 42.500 V92.500 H91 A5 5 0 0 0 96 87.500 V54 A12 12 0 0 0 86 42.500 Z'))
# muela: el contorno rodea el cuadro
o.AP['dental']=(27,17,46,T('M50 9.500 C43 9.500 39 4 29 4 C14 4 5 15 5 30 C5 45 13 52 16 66 C18.500 78 19 96 28 96 C38 96 36 73 50 73 C64 73 62 96 72 96 C81 96 81.500 78 84 66 C87 52 95 45 95 30 C95 15 86 4 71 4 C61 4 57 9.500 50 9.500 Z'))
def svg(k,m=''):
    if m=='blanco': return o.svg(k,'1tinta').replace('currentColor','#fff')
    return o.svg(k,m).replace(f'url(#g-{k}{m})',o.AZ)
if __name__=='__main__':
    os.makedirs('svg',exist_ok=True);G={'logo':open('../final/svg/medicalmanik-logotipo.svg').read()}
    for k in o.NO:
        for m in('','chico','1tinta','blanco'):
            n=k+('-'+m if m else '');G[n]=svg(k,m);open(f'svg/{n}.svg','w').write(G[n])
    open('propuesta.html','w').write(open('plantilla.html').read().replace('/*DATOS*/','const G='+json.dumps({k:'data:image/svg+xml;base64,'+base64.b64encode(x.encode()).decode() for k,x in G.items()})+';'))
