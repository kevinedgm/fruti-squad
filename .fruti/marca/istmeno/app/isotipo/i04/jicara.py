# Jícara pulida. Dos piezas (círculo y cuenco) con separación clara y puntas redondeadas; versión normal y pequeña.
import sys; sys.path[:0]=['../i03','../i02']; sys.dont_write_bytecode=True
from contracambio import C,bajo,svg,centrada
from shapely.ops import unary_union
def red(g,r): return g.buffer(-r,64).buffer(r,64)
def jicara(hueco=2.6,punta=1.5,amp=8,ri=30,union=False):
    w=bajo(50,amp,2*ri); cir=C(50,50,ri).difference(w); cue=C(50,50,46).intersection(w).difference(C(50,50,ri))
    if union: return unary_union([cir,cue]).buffer(1.1,64).buffer(-1.1,64)
    d=hueco/.765   # la onda del cuenco baja d; en el cruce (pendiente ~40°) eso da la separación pedida
    cue=C(50,50,46).intersection(bajo(50+d,amp,2*ri)).difference(C(50,50,ri))
    return unary_union([red(cir,punta),red(cue,punta)])
V={'jicara':jicara(),'jicara-pequena':jicara(4.6,1.2,7,29),'_union':jicara(union=True),'_antes':C(50,50,46).intersection(bajo(50,8,60)).symmetric_difference(C(50,50,30))}
if __name__=='__main__':
    S={k:svg(centrada(g).simplify(.015)) for k,g in V.items()}
    for k,s in S.items():
        if k[0]!='_': open(k+'.svg','w').write(s)
    for k in ('jicara','jicara-pequena'):
        g=[p for p in V[k].geoms]; print(k,len(g),'separación',round(g[0].distance(g[1]),2),'bounds',[round(x,1) for x in V[k].bounds])
    q=lambda k,w,x='':f'<div style="width:{w}px;{x}">{S[k]}</div>'
    zoom=lambda k:'<div class=z>'+S[k].replace('0 0 100 100','2 26 34 34')+'</div>'
    ico=lambda k,w,p,bg,fg:f'<div style="width:{w}px;height:{w}px;border-radius:22.5%;background:{bg};color:{fg};display:grid;place-items:center">{q(k,w*p)}</div>'
    G,O,P,T='#67041F','#DFA015','#FAF6F3','#29211D'
    h=f'''<!doctype html><meta charset=utf-8><title>Jícara · pulida</title><style>body{{margin:0;padding:32px;background:#fff;color:#000;font:14px/1.4 system-ui,sans-serif}}h1{{font-size:22px;margin:0 0 20px}}h2{{font-size:16px;margin:34px 0 12px}}svg{{display:block;width:100%;height:100%}}.f{{display:flex;gap:26px;align-items:center}}.z{{width:190px;height:190px;border:1px solid #ddd}}.l{{font-size:13px;color:#444;margin-top:6px}}.t>div{{display:grid;justify-items:center}}</style><h1>Jícara · pulida</h1>
<div class=f>{q('jicara',300)}<div style="background:#000;color:#fff;padding:40px">{q('jicara',220)}</div></div>
<h2>El punto de contacto, ampliado</h2><div class=f><div>{zoom('_antes')}<div class=l>Antes: se tocan en un punto</div></div><div>{zoom('_union')}<div class=l>Opción unida</div></div><div>{zoom('jicara')}<div class=l>Elegida: separación clara</div></div></div>
<h2>Icono de la app</h2><div class=f>{ico('jicara',190,.66,G,O)}{ico('jicara',190,.66,P,G)}{ico('jicara',96,.66,G,O)}{ico('jicara-pequena',48,.7,G,O)}{ico('jicara-pequena',32,.74,G,O)}</div>
<h2>Tamaños pequeños: normal arriba, versión pequeña abajo</h2>'''
    for k in ('jicara','jicara-pequena'): h+='<div class=f style="margin:10px 0">'+''.join(q(k,w) for w in (64,48,32,24,16))+'</div>'
    open('banco.html','w').write(h)
