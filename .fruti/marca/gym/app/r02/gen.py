# python3 gen.py → app.html: ../progreso-r01/app.html con el kit de ../../kit-r01 aplicado
import os,re,json,runpy
A=os.path.dirname(os.path.abspath(__file__));K=runpy.run_path(A+'/../../kit-r01/gen.py');os.chdir(A)
s=open('../progreso-r01/app.html').read()
def r(a,c,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a);s=s.replace(a,c)
J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
fijo=lambda i:f'<svg class="ic" width="24" height="24" viewBox="0 0 24 24" {K["AT"]} aria-hidden="true">{K["IN"][i]}</svg>'
r('<title>Serie, progreso</title>','<title>Serie, la app</title>');r('</style>',open('kit.css').read()+'</style>')
# la hoja del peso es HTML fijo; lo demás son plantillas
i=s.index('<dialog id="dp"');j=s.index('</dialog>',i);s=s[:i]+s[i:j].replace('>−<','>'+fijo('restar')+'<').replace('>+<','>'+fijo('agregar')+'<')+s[j:]
s=s.replace('>−</button>',">${ic('restar')}</button>").replace('>+</button>',">${ic('agregar')}</button>")
for d,n in(('M6 4 ','hoy'),('M7 6v12','rutinas'),('m3 6 6 5','progreso')):
    s,k=re.subn(r'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="'+d+r'[^"]*"/></svg>',"${ic('"+n+"')}",s);assert k==1,(n,k)
r('<button id="ini">Inicio',"<button id=\"ini\">${ic('atras',20)}Inicio",3)
r('<button data-v="rutinas">Rutinas',"<button data-v=\"rutinas\">${ic('atras',20)}Rutinas");r('<button data-v="progreso">Progreso',"<button data-v=\"progreso\">${ic('atras',20)}Progreso")
for a,i in(('id="mas">Agregar serie','agregar'),('id="nr">Nueva rutina','agregar'),('id="ae">Agregar ejercicio','agregar'),('id="nm">Cambiar nombre','editar'),('id="er2">Eliminar rutina','eliminar')):r(a,a.replace('>',">${ic('"+i+"',"+('20' if i!='agregar' else '24')+")}"))
r("${ord?'Listo':'Ordenar'}","${ic(ord?'listo':'ordenar',20)}${ord?'Listo':'Ordenar'}")
r("${fl('m5 15 7-7 7 7')}","${ic('mover-arriba')}");r("${fl('m5 9 7 7 7-7')}","${ic('mover-abajo')}")
r('aria-pressed="${t==tipo}">','aria-pressed="${t==tipo}">${ic(lim(t))}')
r('aria-pressed="${m==met}">',"aria-pressed=\"${m==met}\">${ic({Báscula:'peso','Cinta métrica':'cinta',Plicómetro:'plicometro',Especialista:'especialista'}[m])}")
r("'<input class=\"tx\" id=\"bq\"","'<div class=\"bw\">'+ic('buscar')+'<input class=\"tx\" id=\"bq\"");r('placeholder="Busca o escribe uno nuevo">','placeholder="Busca o escribe uno nuevo"></div>')
r('<div><span></span>${des?',"<div>${des?ic(/máximo/.test(t)?'maximo':'listo',20):''}<span></span>${des?")
r('<p style="color:var(--sua)">${li.length==1','<p class="di2">${ic(\'descanso\',20)}<span>${li.length==1');r('${y(li)}.</p>','${y(li)}.</span></p>')
# cuerpo
r('<button data-r="${r.id}"><span class="k">','<button data-r="${r.id}">${mapa(r.ex)}<span class="k">')
r('<section><h1 class="k" tabindex="-1">${es(r.n)}</h1>','<section class="cm">${mapa(r.ex)}<h1 class="k" tabindex="-1">${es(r.n)}</h1>')
r('<section><h1 class="k" tabindex="-1">${es(e.n)}</h1>','<section class="cm">${mapa([e])}<h1 class="k" tabindex="-1">${es(e.n)}</h1>',2)
r("<p>${en?'En curso':'Hoy toca'}</p>","${mapa(H.ex)}<p>${en?'En curso':'Hoy toca'}</p>");r('<p>Terminaste</p>','${mapa(H.ex)}<p>Terminaste</p>')
# ilustraciones
r('<section class="ho">','<section class="ho${HR()||!RT.length?\'\':\' os\'}">')
r('<p>Hoy</p><h2 class="k">Descanso</h2>',"${il('descanso')}<p>Hoy</p><h2 class=\"k\">Descanso</h2>")
r('<section class="va0">',"<section class=\"va0\">${il('sin-rutinas')}")
r('<section><h1 class="k" tabindex="-1">${su?',"<section>${h()?il('terminado'):''}<h1 class=\"k\" tabindex=\"-1\">${su?")
r('${H.length?`<section><div class="gb"',"${act==null&&mx&&hm&&hm[0]>mx[0]?`<section class=\"nm\">${il('nuevo-maximo')}<p class=\"k\">Nuevo máximo: ${q(hm[0])} kg</p></section>`:H.length?`<section><div class=\"gb\"")
r("`<p class=\"su2\">${RT.length?'Entrena","`${il('sin-progreso')}<p class=\"su2\">${RT.length?'Entrena")
r(":'<p class=\"su2\">Con 7 días",":(n?'':il('sin-peso'))+'<p class=\"su2\">Con 7 días")
k=open('kit.js').read()
for a,b in{'iconos':J(K['IN']),'ilus':J({i:v[2] for i,v in K['IL'].items()}),'cuerpo':J(K['CU']),'at':K['AT']}.items():k=k.replace('{{'+a+'}}',b)
r('<script>{','<script>{'+k);r("demo('progreso')}</script>","demo('inicio')}</script>")
r('data-m="progreso"','data-m="inicio"');r("ve('progreso')}\n","ve('inicio')}\n") if "ve('progreso')}\n" in s else r("vi={hecho:false};ve('progreso')","vi={hecho:false};ve('inicio')")
open('app.html','w').write(s);print(len(s)//1024,'KB')
