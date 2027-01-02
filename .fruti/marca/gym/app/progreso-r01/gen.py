# python3 gen.py → app.html. Parte de ../rutinas-r01/app.html (correr antes su gen.py) y agrega Progreso
import os,re
os.chdir(os.path.dirname(os.path.abspath(__file__)));s=open('../rutinas-r01/app.html').read()
def r(a,c,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a);s=s.replace(a,c)
r('<title>Serie, rutinas</title>','<title>Serie, progreso</title>')
s=re.sub(r'(<meta name="claude:search" content=")[^"]*',r'\1Prototipo completo de Serie, una app personal de gym: inicio, entrenar, rutinas y progreso, con fuerza por ejercicio, peso con promedio de 7 días, grasa corporal y entrenos por semana.',s,count=1)
r('</style>',open('progreso.css').read()+'</style>')
r('data-m="rutinas"','data-m="progreso"')
r('<button data-s="Progreso">','<button data-v="progreso" ${i==2?\'aria-current="page"\':\'\'}>')
r('data-v="rutinas" ${i?','data-v="rutinas" ${i==1?')
r("cero(p=='cero');vi={hecho:false};ve('rutinas')","cero(p=='cero');siembra(p=='cero');vi={hecho:false};ve('progreso')")
r("demo('rutinas')}</script>",open('progreso.js').read()+"demo('progreso')}</script>")
r('function pinta(foco){','let pinta=function(foco){');r("foco=='h1'})}\n","foco=='h1'})};\n")
open('app.html','w').write(s)
