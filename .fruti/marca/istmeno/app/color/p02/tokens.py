# ISTMEÑO app · tokens «Cobre y grafito». Genera final/istmeno-tokens.css y comprueba contraste y distancia entre tonos.
import sys,os; sys.dont_write_bytecode=True
A=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,A+'/../../../color/c03')
from escalas import escala,cr,hex2oklch,PASOS
import math
W='#FFFFFF'
E={'grafito':escala(250,.022,0,.004),'cobre':escala(41,.105,8),'error':escala(16,.20,4),'aviso':escala(92,.14,6),'info':escala(248,.13,6)}
E['grafito'].update({50:'#F4F6F7',200:'#D3D8DC',700:'#46505A',900:'#1B2026'}); E['cobre'].update({300:'#E2A283',600:'#94492E'})   # paleta elegida, exacta
ROL=[('superficies',[('s-fondo','grafito-50'),('s-superficie',W),('s-hundida','grafito-100'),('s-hover','grafito-50'),('s-seleccion','cobre-50'),('s-marca','grafito-900'),('s-inversa','grafito-900')]),
('acentos',[('a-acento','cobre-600'),('a-acento-hover','cobre-700'),('a-acento-suave','cobre-100'),('a-acento-linea','cobre-300'),('a-marca','cobre-300')]),
('texto, líneas y foco',[('t-texto','grafito-900'),('t-texto-2','grafito-700'),('t-deshabilitado','grafito-400'),('t-linea','grafito-200'),('t-linea-fuerte','grafito-300'),('t-borde-control','grafito-500'),('t-sobre-marca',W),('t-sobre-marca-2','grafito-200'),('t-sobre-inversa',W),('t-sobre-inversa-2','grafito-300'),('t-sobre-acento',W),('t-foco','cobre-600'),('t-foco-sobre-marca','cobre-300')]),
('acción principal: grafito',[('accion','grafito-900'),('accion-hover','grafito-700'),('sobre-accion',W)]),
('estados: siempre con icono y texto',[('error','error-700'),('error-fondo','error-50'),('error-borde','error-300'),('error-icono','error-600'),('aviso','aviso-800'),('aviso-fondo','aviso-50'),('aviso-borde','aviso-300'),('aviso-icono','aviso-600'),('info','info-800'),('info-fondo','info-100'),('info-borde','info-300'),('info-icono','info-600')]),
('terminado: grafito sólido con ✓ (sin verde)',[('exito',W),('exito-fondo','grafito-700'),('exito-borde','grafito-700'),('exito-icono',W)])]
R={k:v for _,l in ROL for k,v in l}
def h(n):
    v=R.get(n,n)
    if v[0]=='#': return v
    e,p=v.rsplit('-',1); return E[e][int(p)]
PAR=[(a,b,4.5) for a in ('t-texto','t-texto-2','a-acento') for b in ('s-fondo','s-superficie','s-hundida','s-seleccion')]+[('a-acento-hover','a-acento-suave',4.5),('t-sobre-marca','s-marca',4.5),('t-sobre-marca-2','s-marca',4.5),('a-marca','s-marca',4.5),('t-sobre-inversa-2','s-inversa',4.5),('t-sobre-acento','a-acento',4.5),('sobre-accion','accion',4.5),('sobre-accion','accion-hover',4.5),('error','error-fondo',4.5),('error','s-superficie',4.5),('aviso','aviso-fondo',4.5),('info','info-fondo',4.5),('exito','exito-fondo',4.5),
 ('t-borde-control','s-superficie',3),('t-borde-control','s-hundida',3),('t-foco','s-superficie',3),('t-foco','s-fondo',3),('t-foco-sobre-marca','s-marca',3),('error-icono','error-fondo',3),('aviso-icono','aviso-fondo',3),('info-icono','info-fondo',3)]
def dE(a,b):
    f=lambda x:(lambda L,C,H:(L,C*math.cos(math.radians(H)),C*math.sin(math.radians(H))))(*hex2oklch(x)); return math.dist(f(a),f(b))
if __name__=='__main__':
    r=[(a,b,cr(h(a),h(b)),m) for a,b,m in PAR]; mal=[x for x in r if x[2]<x[3]]
    print(len(r),'pares; fallan',mal,'; mínimos texto %.1f, control %.1f'%(min(x[2] for x in r if x[3]==4.5),min(x[2] for x in r if x[3]==3)))
    for s in ('error','aviso','info'): print(s,'tono %.0f'%hex2oklch(E[s][600])[2],'vs cobre %.0f'%hex2oklch(E['cobre'][600])[2],'deltaE',round(dE(E[s][600],E['cobre'][600]),3))
    for k,e in E.items(): print(k,*[e[p] for p in PASOS])
    assert not mal
    L=[':root{','  /* ISTMEÑO app · «Cobre y grafito». Solo tema claro. Generado por app/color/p02/tokens.py: no editar a mano. */']
    for k,e in E.items(): L+=[f'  --ist-{k}-{p}:{e[p]};' for p in PASOS]
    for t,l in ROL: L+=[f'  /* {t} */']+[f'  --ist-{k}:{v if v[0]=="#" else f"var(--ist-{v})"};' for k,v in l]
    L+=['  /* sombras */','  --ist-sombra-1:0 1px 2px rgba(27,32,38,.06),0 2px 8px rgba(27,32,38,.05);','  --ist-sombra-2:0 6px 20px rgba(27,32,38,.25);','  /* tipografía: Archivo (OFL) */',"  --ist-fuente:'Archivo',system-ui,sans-serif;",'  --ist-peso-texto:400;','  --ist-peso-medio:600;','  --ist-peso-fuerte:700;','  --ist-cifras:tabular-nums;',
 '  /* roles de letra: escala recomendada de .fruti/contracts/typography.yaml, en rem */','  --ist-letra-titulo:700 1.875rem/2.125rem var(--ist-fuente);','  --ist-letra-bloque:700 1.125rem/1.5rem var(--ist-fuente);','  --ist-letra-texto:400 1rem/1.5rem var(--ist-fuente);','  --ist-letra-accion:700 1rem/1.5rem var(--ist-fuente);','  --ist-letra-chica:500 .875rem/1.25rem var(--ist-fuente);','  --ist-letra-etiqueta:600 .8125rem/1rem var(--ist-fuente);',
 '  /* medida y movimiento: PROPUESTO en entrada r01, falta aprobar */']+[f'  --ist-esp-{i}:{v}px;' for i,v in enumerate((4,8,12,16,24,32),1)]+['  --ist-radio-control:12px;','  --ist-objetivo:44px;','  --ist-alto-control:52px;','  --ist-mov-rapido:160ms;','  --ist-mov-medio:320ms;','  --ist-mov-entrada:1600ms;','  --ist-mov-curva:cubic-bezier(.2,.8,.2,1);','}','@media (min-width:600px){:root{--ist-letra-titulo:700 2.25rem/2.5rem var(--ist-fuente)}}']
    open(A+'/../../../final/istmeno-tokens.css','w').write('\n'.join(L)+'\n')
