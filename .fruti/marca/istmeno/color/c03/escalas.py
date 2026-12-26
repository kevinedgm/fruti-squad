# ISTMEÑO · color ronda 3: escalas por tono (OKLCH) y separación marca ↔ semánticos.
# Principios aplicados (de Refactoring UI, desde conocimiento general: la skill no está instalada en esta sesión):
#  - definir de antemano 9-10 tonos por color (50..900), no inventar colores sueltos;
#  - grises con matiz cálido (de la marca), no grises puros;
#  - girar ligeramente el tono al aclarar/oscurecer para no apagar el color;
#  - insignias: fondo claro del tono + texto oscuro del mismo tono (contraste invertido), no blanco sobre saturado;
#  - el color nunca va solo: icono o texto acompañan a cada estado.
import json,math,sys,os
def lin(c): return c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4
def gam(c): return 12.92*c if c<=.0031308 else 1.055*c**(1/2.4)-.055
def hex2oklch(h):
    h=h.lstrip('#'); r,g,b=[lin(int(h[i:i+2],16)/255) for i in (0,2,4)]
    l=.4122214708*r+.5363325363*g+.0514459929*b; m=.2119034982*r+.6806995451*g+.1073969566*b; s=.0883024619*r+.2817188376*g+.6299787005*b
    l,m,s=[x**(1/3) for x in (l,m,s)]
    L=.2104542553*l+.7936177850*m-.0040720468*s; a=1.9779984951*l-2.4285922050*m+.4505937099*s; bb=.0259040371*l+.7827717662*m-.8086757660*s
    return L,math.hypot(a,bb),math.degrees(math.atan2(bb,a))%360
def oklch2rgb(L,C,H):
    a=C*math.cos(math.radians(H)); b=C*math.sin(math.radians(H))
    l=(L+.3963377774*a+.2158037573*b)**3; m=(L-.1055613458*a-.0638541728*b)**3; s=(L-.0894841775*a-1.2914855480*b)**3
    return (4.0767416621*l-3.3077115913*m+.2309699292*s,-1.2684380046*l+2.6097574011*m-.3413193965*s,-.0041960863*l-.7034186147*m+1.7076147010*s)
def oklch2hex(L,C,H):
    while True:
        r=oklch2rgb(L,C,H)
        if all(-1e-4<=x<=1+1e-4 for x in r) or C<1e-3: break
        C*=.97
    return '#'+''.join(f'{round(max(0,min(1,gam(max(0,x))))*255):02X}' for x in r)
def lum(h):
    h=h.lstrip('#'); c=[lin(int(h[i:i+2],16)/255) for i in (0,2,4)]; return .2126*c[0]+.7152*c[1]+.0722*c[2]
def cr(a,b): A,B=lum(a),lum(b); return (max(A,B)+.05)/(min(A,B)+.05)
PASOS=[50,100,200,300,400,500,600,700,800,900]
LS=[.975,.94,.87,.78,.67,.575,.49,.41,.33,.255]
def escala(H,Cmax,giro=0,cmin=.012):
    out={}
    for i,(p,L) in enumerate(zip(PASOS,LS)):
        t=i/9; f=(t/.55)**.8 if t<.55 else 1-.35*((t-.55)/.45)   # croma sube hasta 500-600 y se mantiene alta en los oscuros
        C=cmin+(Cmax-cmin)*f
        out[p]=oklch2hex(L,C,H+giro*(.5-t))                               # gira el tono: claros hacia un lado, oscuros al otro
    return out
ORO='#DFA015'; GRANATE='#8E1B2E'
E={
 'neutro':  escala(hex2oklch(GRANATE)[2]+30,.018,0,.006),   # gris cálido, apenas teñido de la marca
 'granate': escala(hex2oklch(GRANATE)[2],.17,8),
 'oro':     escala(hex2oklch(ORO)[2],.15,10),
 'error':   escala(32,.19,6),     # bermellón: se aleja del granate (≈10°) hacia el naranja-rojo
 'aviso':   escala(62,.15,8),     # ámbar anaranjado: se aleja del oro de la marca (≈80°)
 'exito':   escala(150,.13,6),
 'info':    escala(245,.13,6),
}
if __name__=='__main__':
    base={k:hex2oklch(v) for k,v in (('granate',GRANATE),('oro',ORO))}
    json.dump({'escalas':E,'base_oklch':base},open(os.path.join(os.path.dirname(__file__),'escalas.json'),'w'),indent=1)
    for k,v in E.items(): print(k.ljust(8),' '.join(v[p] for p in PASOS), ' tono %.0f°'%hex2oklch(v[600])[2])
    print('granate base',['%.2f'%x for x in base['granate']],'oro base',['%.2f'%x for x in base['oro']])
