# Ronda 2: ideas, no objetos. Cada símbolo nace de un concepto del producto o del logo.
import math,sys,os
sys.path.insert(0,'../s01')
from simbolos import R,tri,onda,svg
from shapely.geometry import Polygon,Point,LineString,box
from shapely.ops import unary_union
from shapely import affinity
def a_istmo():   # dos masas unidas por un cuello ondulado: el istmo, y el cuello del alambique
    izq=Point(28,52).buffer(22,64); der=Point(74,48).buffer(18,64)
    cuello=LineString([(x,50+5*math.sin((x-28)/46*2*math.pi)) for x in [28+i*46/40 for i in range(41)]]).buffer(7,cap_style=1)
    return R(unary_union([izq,der,cuello]),1.5)
def b_ene():     # la Ñ como monograma: los vacíos de una N gruesa ya son triángulos (el calado)
    N=R(box(16,30,84,90),9)
    v1=Polygon([(36,44),(36,84),(58,84)]); v2=Polygon([(64,36),(64,76),(42,36)])
    t=onda(14,4.5,24,76,1,9)
    return unary_union([N.difference(unary_union([R(v1,1.5),R(v2,1.5)])),t])
def c_cortes():  # destilación en tres cortes: puntas, corazón, colas (y el lote como estratos)
    T=R(Polygon([(50,8),(92,90),(8,90)]),6)
    return T.difference(unary_union([box(0,36,100,41),box(0,67,100,72)]))
def d_hueco():   # una masa de piedra (horno) con un solo calado: la espina del agave, la llama
    M=R(box(12,12,88,88),18)
    v=R(Polygon([(50,26),(66,88),(34,88)]),2)
    return M.difference(v)
D={'a':('A · Istmo','Dos masas unidas por un cuello ondulado: el Istmo entre dos mares, el cuello del alambique y la tilde, en una sola forma.',a_istmo),
   'b':('B · Ñ calada','Monograma: los huecos de una N gruesa ya son triángulos, el calado del logo. La tilde la corona. Ninguna app de mezcal es «una letra».',b_ene),
   'c':('C · Tres cortes','La destilación tiene tres cortes: puntas, corazón y colas. El símbolo es el proceso, y también los estratos de un lote trazado.',c_cortes),
   'd':('D · Un solo calado','Una masa de piedra (el horno) con un único hueco: espina de agave o llama. El bordado reducido a un gesto.',d_hueco)}
if __name__=='__main__':
    for k,(t,i,f) in D.items(): open(f'{k}.svg','w').write(svg(f()))
    cel=lambda k,z,bg,fg: f'<div class=m style="width:{z+24}px;height:{z+24}px;background:{bg};color:{fg}"><div style="width:{z}px;height:{z}px">{open(k+".svg").read()}</div></div>'
    h=['<!doctype html><meta charset=utf-8><title>App · símbolo · ronda 2</title><style>body{margin:0;padding:28px;background:#E9E6E0;font:14px/1.45 system-ui,sans-serif;color:#29211D}h1{font-size:22px;margin:0}section{display:grid;grid-template-columns:260px auto;gap:18px;margin:22px 0;align-items:center}h2{font-size:16px;margin:0}p{margin:4px 0 0;color:#5f544c}.f{display:flex;gap:10px;align-items:end}.m{border-radius:18px;display:grid;place-items:center}.m svg{width:100%;height:100%;display:block}</style><h1>Símbolo pictórico de la app · ronda 2 · conceptos</h1><div>Ya no ilustra objetos: cada forma condensa una idea del producto o del logo. Una sola tinta; 160, 48 y 24 px.</div>']
    for k,(t,i,f) in D.items():
        h.append(f'<section><div><h2>{t}</h2><p>{i}</p></div><div class=f>{cel(k,160,"#67041F","#DFA015")}{cel(k,48,"#67041F","#DFA015")}{cel(k,24,"#67041F","#DFA015")}{cel(k,160,"#FAF6F3","#29211D")}{cel(k,48,"#FAF6F3","#29211D")}{cel(k,24,"#FAF6F3","#29211D")}</div></section>')
    open('banco.html','w').write(''.join(h))
