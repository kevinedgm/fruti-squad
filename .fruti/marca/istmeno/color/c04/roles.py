# ISTMEÑO · ronda 4: roles de superficie, acento y contraste sobre las escalas congeladas (c03).
import sys,os,json
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','c03'))
from escalas import E,cr,ORO
N,G,O,I,R=E['neutro'],E['granate'],E['oro'],E['info'],E['error']
W='#FFFFFF'
SUP={  # superficies, de atrás hacia adelante
 'fondo':N[50],'superficie':W,'hundida':N[100],'hover':N[50],'seleccion':G[50],'marca':G[800],'inversa':N[900]}
ACE={'acento':G[700],'acento-hover':G[800],'acento-suave':G[100],'acento-linea':G[300],'oro':ORO}
SOBRE={'texto':N[900],'texto-2':N[600],'texto-3':N[600],'deshabilitado':N[400],'linea':N[200],'linea-fuerte':N[300],'borde-control':N[500],
 'sobre-marca':W,'sobre-marca-2':G[100],'sobre-inversa':W,'sobre-inversa-2':N[300],'sobre-acento':W,'foco':G[700]}
PARES=[('texto / fondo',SOBRE['texto'],SUP['fondo'],4.5),('texto / superficie',SOBRE['texto'],W,4.5),('texto / hundida',SOBRE['texto'],SUP['hundida'],4.5),('texto / selección',SOBRE['texto'],SUP['seleccion'],4.5),
 ('texto-2 / superficie',SOBRE['texto-2'],W,4.5),('texto-2 / hundida',SOBRE['texto-2'],SUP['hundida'],4.5),('texto-2 / selección',SOBRE['texto-2'],SUP['seleccion'],4.5),
 ('enlace (acento) / superficie',ACE['acento'],W,4.5),('enlace (acento) / fondo',ACE['acento'],SUP['fondo'],4.5),('acento / selección',ACE['acento'],SUP['seleccion'],4.5),
 ('sobre-acento / acento',W,ACE['acento'],4.5),('sobre-marca / marca',W,SUP['marca'],4.5),('sobre-marca-2 / marca (nav inactiva)',SOBRE['sobre-marca-2'],SUP['marca'],4.5),('oro / marca (logo, indicador)',ORO,SUP['marca'],3),
 ('sobre-inversa / inversa',W,SUP['inversa'],4.5),('sobre-inversa-2 / inversa',SOBRE['sobre-inversa-2'],SUP['inversa'],4.5),
 ('borde-control / superficie',SOBRE['borde-control'],W,3),('borde-control / hundida',SOBRE['borde-control'],SUP['hundida'],3),('foco / superficie',SOBRE['foco'],W,3),('foco / fondo',SOBRE['foco'],SUP['fondo'],3),('indicador selección (acento) / selección',ACE['acento'],SUP['seleccion'],3)]
if __name__=='__main__':
    for n,a,b,m in PARES: print(f'{cr(a,b):5.1f} {"OK " if cr(a,b)>=m else "MAL"} {n}')
    print('superficie vs fondo',round(cr(W,N[50]),2),'hundida vs superficie',round(cr(N[100],W),2))
