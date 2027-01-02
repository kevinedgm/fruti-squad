# python3 gen.py → app.html. Parte de ../entrenar-r01 y le conecta las rutinas editables
import os,json,re
os.chdir(os.path.dirname(os.path.abspath(__file__)));L=lambda n:open(f'../../final/svg/{n}.svg').read()
b=open('../inicio-r01/plantilla.html').read().split('</style>')[0].replace('<title>Serie, inicio</title>','<title>Serie, rutinas</title>')
i=b.index('<meta name="claude:search"');j=b.index('>',i)+1
b=b[:i]+'<meta name="claude:search" content="Prototipo de Serie, una app personal de gym: armar rutinas con días, ejercicios, series, meta de repeticiones y cardio, duración del plan, y entrenar con ellas.">'+b[j:]
s=open('../entrenar-r01/cuerpo.html').read()
def r(a,c,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a);s=s.replace(a,c)
def x(p,c):
    global s
    s,k=re.subn(p,lambda m:c,s,count=1,flags=re.S);assert k==1,p
r('</style>',open('rutinas.css').read()+'</style>')
x(r'aria-label="Pantalla que se muestra">.*?</div>','aria-label="Ejemplo que se muestra"><button data-m="rutinas">Con tu plan</button><button data-m="cero">Desde cero</button></div>')
r('<script>{','<dialog id="sh" aria-labelledby="st"></dialog>\n<script>{')
# datos
x(r'const EX=\[\{.*?\}\];\n','''const E=(n,prev,ob,pa,s)=>{const t=prev.length?Math.max(...prev.map(p=>p[0])):0;return{n,prev,ob,pa,s:s||prev.length,log:[],x:0,his:prev.length?[4,3,3,2,1,0].map(k=>Math.max(pa,t-k*pa)):[]}};
const PLAN=()=>[{id:1,n:'Pierna',c:25,ex:[E('Desplantes',[[20,12],[30,10],[35,8]],8,2.5),E('Sentadilla',[[40,12],[60,10],[70,8],[70,7]],8,5),E('Peso muerto rumano',[[40,12],[50,10],[55,10]],10,2.5),E('Extensión de pierna',[[30,15],[40,12],[45,11]],12,2.5),E('Pantorrilla',[[40,15],[50,15]],15,5)]},
{id:2,n:'Espalda, hombro posterior y bíceps',c:25,ex:[E('Jalón al pecho',[[35,12],[45,10],[50,9]],10,5),E('Remo con barra',[[30,12],[40,10],[45,8]],8,2.5),E('Remo en polea',[[35,12],[40,12],[45,10]],10,5),E('Face pull',[[15,15],[20,15],[20,13]],15,2.5),E('Curl con barra',[[15,12],[20,10],[22.5,8]],10,2.5),E('Curl martillo',[[8,12],[10,11]],12,2.5)]},
{id:3,n:'Pecho, tríceps y hombro',c:0,ex:[E('Press de banca',[[40,12],[50,10],[60,8],[60,7]],8,2.5),E('Press inclinado',[[30,12],[40,10],[45,8]],8,2.5),E('Press militar',[[20,12],[30,9],[35,8]],8,2.5),E('Elevación lateral',[[6,15],[8,12],[8,12]],12,1),E('Extensión en polea',[[20,15],[25,12],[30,10]],12,2.5)]}];
let RT,SEM,SEMS,EX,PRE,KG;const pv=e=>e.prev.slice(-e.s),HR=()=>RT.find(r=>r.id==SEM[3]);
''')
x(r'const META=.*?,PRE=(?=\[)','const META=()=>EX.reduce((a,e)=>a+e.s,0),PRE0=');r(',KG=[',',KG0=[')
r('let vi,peso=null,en=false,x=0,log,ex,dr','let vi,peso=null,en=false,x=0,dr')
x(r'const cero=.*?;\n',"const cero=v=>{RT=v?[]:PLAN();SEM=v?Array(7).fill(null):[1,2,3,1,2,3,null];SEMS=12;PRE=v?[]:PRE0;KG=v?[]:KG0;EX=HR()?.ex||[];x=0;ed=null;mi=null;tipo='Caminadora';en=false;peso=null};\n")
r('EX[i].prev.length+ex[i],h=()=>log.reduce((a,l)=>a+l.length,0)','EX[i].s+EX[i].x,h=()=>EX.reduce((a,e)=>a+e.log.length,0)')
x(r"function demo\(p\)\{.*?\n","function demo(p){cero(p=='cero');vi={hecho:false};ve('rutinas');document.querySelectorAll('[data-m]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.m==p))}\n")
r("document.querySelectorAll('[data-m]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.m==vi.p));","")
s=re.sub(r'\blog\[(\w)\]',r'EX[\1].log',s);r('ex[x]++','EX[x].x++')
s=s.replace('EX[i].prev','pv(EX[i])');s=re.sub(r'(?<![\w.])e\.prev\b(?!\.slice)','pv(e)',s)
r("if(k!=pv(e).indexOf(top))","if(!p)return{s:e.log.at(-1)||['',e.ob],t:'Primera vez',n:1};if(k!=pv(e).indexOf(top))")
r("return['extra',0]","return['Nueva',0]");r('nue=s[0]>mx[0]','nue=mx&&s[0]>mx[0]')
r("${m.t?'Meta: ':''}${S(m.s)}</span><span>${m.t||''}","${m.n?'Por anotar':(m.t?'Meta: ':'')+S(m.s)}</span><span>${m.n?'':m.t||''}")
r('El lunes llegaste a ${S(mx)}',"${mx?`La vez pasada llegaste a ${S(mx)}`:'Primera vez. Lo de hoy será tu punto de partida.'}")
r("'Lunes: '","'Antes: '");r('comparada con la del lunes','comparada con la vez pasada')
x(r'(?<=</p></section>\n )<section><div class="gb"','${H.length?`<section><div class="gb"');r('Peso máximo de cada sesión, en kilos</p></section>',"Peso máximo de cada sesión, en kilos</p></section>`:''}")
r('meta(x,pv(e).indexOf(mx)).s[0])','mx?meta(x,pv(e).indexOf(mx)).s[0]:0)')
s=s.replace('<b>Pierna</b>','<b style="text-align:center">${es(HR().n)}</b>')
r("${sig<0?'Ir al cardio':'Sigue: '+EX[sig].n}","${sig<0?(HR().c?'Ir al cardio':'Terminar'):'Sigue: '+es(EX[sig].n)}")
r("if(+d.x<0)ve('cardio');","if(+d.x<0){if(HR().c)ve('cardio');else{mi=0;ve('fin',true)}}")
r('<p>La vez pasada: Caminadora, 25 min</p>',"<p>${KG.length?'La vez pasada: Caminadora, 25 min':`Tu plan: ${HR().c} min`}</p>");r('value="${mi??25}"','value="${mi??HR().c}"')
x(r'<button data-x="-1" aria-label="Cardio"(.*?)</u></i></button></div>`;',"${HR().c?`<button data-x=\"-1\" aria-label=\"Cardio\" ${vi.p=='cardio'?'aria-current=\"step\"':''}><i><u style=\"width:${mi!=null?100:0}%\"></u></i></button>`:''}</div>`;")
s=s.replace('${e.n}','${es(e.n)}').replace('<b>${r[0]}</b>','<b>${es(r[0])}</b>')
r('value="${q(dr[0])}"','value="${dr[0]===""?"":q(dr[0])}" placeholder="0"')
# inicio
r('${ok?4:3} de 6 entrenos, ${50+(ok?mi||0:0)} min de cardio',"${RT.length?`${PRE.length+(ok?1:0)} de ${pl(SEM.filter(Boolean).length,'entreno')}, ${(PRE.length?50:0)+(ok?mi||0:0)} min de cardio`:'Cada serie que termines suma una raya.'}")
r("'i==3?'".strip("'"),'i==PRE.length?')
x(r'<section class="ho">\$\{ok\?.*?</section>(?=<section class="pe">)','''<section class="ho">${(H=>{const m=R(SEM[4]);if(!H)return RT.length?`<p>Hoy</p><h2 class="k">Descanso</h2><p>${m?`Mañana toca ${es(m.n)}.`:'No tienes rutina asignada para hoy.'}</p>`:`<p>Para empezar</p><h2 class="k">Arma tu rutina</h2><p>Elige tus días y ejercicios</p><button class="b k" data-v="rutinas">Ir a Rutinas</button>`;if(ok)return`<p>Terminaste</p><h2 class="k">${es(H.n)}</h2><p>${m?`Mañana toca ${es(m.n)}.`:'Mañana descansas.'}</p>`;return`<p>${en?'En curso':'Hoy toca'}</p><h2 class="k">${es(H.n)}</h2><p>${en?`${n} de ${META()} series. Vas en ${es(EX[x].n)}.`:det(H)}</p>${EX.length?`<button class="b k" id="go">${en?'Seguir':'Empezar'}</button>`:`<button class="b k" data-r="${H.id}">Agregar ejercicios</button>`}`})(HR())}</section>''')
r('function pes(){const K=KG.concat(peso?[peso]:[]),n=K.length,','''function pes(){const K=KG.concat(peso?[peso]:[]),n=K.length;if(n<7)return`<p style="margin-bottom:2px">Peso de hoy</p><div class="f"><div class="v k">${n?f(peso)+' <small>kg</small>':'Sin datos'}</div><button class="b k" id="an">${n?'Corregir':'Anotar'}</button></div><p style="margin-top:10px">Con 7 días anotados verás tu promedio.</p>`;const ''')
r('f(peso||KG.at(-1))','f(peso||KG.at(-1)||80)')
r('const NAV=`<nav aria-label="Secciones"><button aria-current="page">','const NAV=i=>`<nav aria-label="Secciones"><button data-v="inicio" ${i?\'\':\'aria-current="page"\'}>')
r('<button data-s="Rutinas">','<button data-v="rutinas" ${i?\'aria-current="page"\':\'\'}>');r('${NAV}','${NAV(0)}')
r("demo('inicio')}</script>",open('rutinas.js').read()+"demo('rutinas')}</script>")
open('app.html','w').write((b+s).replace('{{cuentas}}',json.dumps([L(f'cuenta-{k}') for k in range(1,6)])).replace('{{simbolo}}',L('simbolo')))
