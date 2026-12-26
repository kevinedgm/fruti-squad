# Arma el sistema de diseño publicable en fuentes/sistema/project: tokens, componentes, recursos y textos. Todo sale de la fuente real.
import sys,os,re,json,shutil,datetime; sys.dont_write_bytecode=True
A=os.path.dirname(os.path.abspath(__file__)); M=A+'/..'; F=M+'/final'; C=M+'/app/componentes'; PA=M+'/app/pantallas'
sys.path[:0]=[A,C+'/marca',M+'/app/color/p02',M+'/color/c03',M+'/app/isotipo/i04',M+'/app/isotipo/i03',M+'/app/isotipo/i02']
from kit import V,T,val,simbolo,camino; from logo import svg; from marca import onda; from escalas import cr
O=M+'/fuentes/sistema/project'; shutil.rmtree(M+'/fuentes/sistema',ignore_errors=True)
def W(p,t): os.makedirs(os.path.dirname(f'{O}/{p}'),exist_ok=True); open(f'{O}/{p}','w').write(t)
L=lambda p:open(p).read(); X=json.load(open(M+'/fuentes/piezas.json')); H=lambda n:val(V['ist-'+n])
# --- tokens
U={'s-fondo':'Fondo de la página de trabajo.','s-superficie':'Tarjetas, campos y barra de celular.','s-hundida':'Zonas hundidas y círculo detrás de un icono.','s-hover':'Fila al pasar el puntero.','s-seleccion':'Fondo de algo seleccionado.','s-marca':'Cabecera, barra lateral y campo del logo.','s-inversa':'Nota breve que flota.',
'a-acento':'Enlaces y punto de hoy en la gráfica. Texto sobre ist-s-fondo, ist-s-superficie, ist-s-hundida e ist-s-seleccion.','a-acento-hover':'Enlace al pasar el puntero. También sobre ist-a-acento-suave.','a-acento-suave':'Fondo suave con texto ist-a-acento-hover.','a-acento-linea':'Línea decorativa de cobre. No lleva significado: no llega a 3 a 1 sobre blanco.','a-marca':'El sol, el símbolo y los iconos del botón. Solo sobre ist-s-marca.',
't-texto':'Texto principal sobre todas las superficies claras.','t-texto-2':'Texto secundario sobre todas las superficies claras.','t-deshabilitado':'Solo texto deshabilitado. No llega a 4.5 a 1: nunca para algo que haya que leer.','t-linea':'Separa filas y rodea tarjetas. Decorativa.','t-linea-fuerte':'Línea que une etapas. Decorativa.','t-borde-control':'Borde de campos y botón secundario. Cumple 3 a 1.','t-sobre-marca':'Texto sobre ist-s-marca.','t-sobre-marca-2':'Texto secundario sobre ist-s-marca.','t-sobre-inversa':'Texto de la nota, sobre ist-s-inversa.','t-sobre-inversa-2':'Texto secundario sobre ist-s-inversa.','t-sobre-acento':'Texto sobre ist-a-acento.','t-foco':'Anillo de foco de 2 px sobre superficies claras.','t-foco-sobre-marca':'Anillo de foco sobre ist-s-marca.',
'accion':'Fondo del botón principal.','accion-hover':'Botón principal al pasar el puntero.','sobre-accion':'Texto del botón principal.'}
for e,n in(('error','Error'),('aviso','Aviso'),('info','Información')): U.update({e:f'{n}: texto sobre ist-{e}-fondo e ist-s-superficie.',e+'-fondo':f'{n}: fondo del mensaje.',e+'-borde':f'{n}: borde decorativo del mensaje.',e+'-icono':f'{n}: icono sobre ist-{e}-fondo. Siempre junto a texto.'})
U.update({'exito':'Terminado: texto sobre ist-exito-fondo.','exito-fondo':'Terminado: grafito sólido. No hay verde.','exito-borde':'Terminado: borde.','exito-icono':'Terminado: la ✓ sobre ist-exito-fondo.'})
usa={}
for k,v in V.items():
    m=re.fullmatch(r'var\(--(ist-(?:grafito|cobre|error|aviso|info)-\d+)\)',v)
    if m: usa.setdefault(m.group(1),[]).append(k)
esc=[k for k in V if re.fullmatch(r'ist-(grafito|cobre|error|aviso|info)-\d+',k)]
color=[]
for k in [k for k in V if k[4:] in U]: color.append({'name':k,'value':re.sub(r'var\(--(.+)\)',r'{\1}',V[k]),'usage':U[k[4:]]})
for k in esc: color.append({'name':k,'value':V[k],'usage':'Base de '+', '.join(usa[k])+'.' if k in usa else 'Paso de la escala, sin papel asignado. Usa antes un token con papel.'})
rol={'titulo':('Título de la pantalla. Desde 600 px crece a 36/40.','Faltan 3 tareas'),'bloque':('Título de un grupo o tarjeta.','Qué toca hoy'),'accion':('Botones y nombre de una fila.','Guardar'),'texto':('Texto corrido y campos.','Lo que falte mañana aparecerá aquí.'),'chica':('Detalle, fecha y enlaces.','Espadín 01 · día 7'),'etiqueta':('Etiqueta de campo y de navegación. Es el tamaño mínimo.','Temperatura')}
def estilo(k):
    p,tl=V['ist-letra-'+k].split(' ')[:2]; t,l=tl.split('/'); return {'name':k,'fontSize':t,'lineHeight':l,'fontWeight':int(p),'usage':rol[k][0],'sample':rol[k][1]}
g=lambda pre,us:{'tokens':[{'name':k,'value':V[k],'usage':us.get(k[4:],'')} for k in V if k[4:].startswith(pre)]}
tok={'name':'ISTMEÑO','version':1,'color':{'themes':[{'id':'claro','name':'Claro'}],'tokens':color},
'type':{'fonts':[{'family':'Archivo','file':f'fonts/Archivo-{w}.ttf','weight':str(w)} for w in(400,600,700)],'families':{'archivo':'Archivo, system-ui, sans-serif'},'groups':[{'name':'Pantallas','family':'archivo','styles':[estilo(k) for k in rol]}]},
'spacing':{**g('esp',{'esp-1':'Icono y texto pegados.','esp-2':'Etiqueta y campo.','esp-3':'Dentro de una fila.','esp-4':'Margen en celular y relleno de tarjeta.','esp-5':'Entre grupos.','esp-6':'Entre columnas en computadora.'}),'note':'Propuesto: falta aprobarlo.'},
'radius':{**g('radio',{'radio-control':'Botones, campos y tarjetas. Los círculos van aparte.'}),'note':'Propuesto: falta aprobarlo.'},
'shadow':{'tokens':[{'name':'ist-sombra-1','value':V['ist-sombra-1'],'usage':'Tarjetas en reposo.'},{'name':'ist-sombra-2','value':V['ist-sombra-2'],'usage':'Nota que flota.'}]},
'altura':{'tokens':[{'name':'ist-objetivo','value':V['ist-objetivo'],'usage':'Tamaño mínimo de cualquier cosa que se toca.'},{'name':'ist-alto-control','value':V['ist-alto-control'],'usage':'Alto del botón principal y del campo.'}]}}
W('tokens.json',json.dumps(tok,ensure_ascii=False,indent=1))
ya={t['name'] for f in('color','spacing','radius','shadow','altura') for t in tok[f]['tokens']}
resto=''.join(f'  --{k}:{v};\n' for k,v in V.items() if k not in ya)
ent=L(PA+'/entrada/r01/coco/entrada.css'); campo='\n'.join(l for l in ent.split('\n') if re.match(r'\.(campo|caja|falta)',l))
W('components/bundle.css','/* ISTMEÑO · estilos de los componentes. Los colores y medidas viven en tokens.json; aquí solo la letra compuesta y el movimiento */\n:root{\n'+resto+'}\n@media (min-width:600px){:root{--ist-letra-titulo:700 2.25rem/2.5rem var(--ist-fuente)}}\n'+'\n'.join([L(C+f'/{x}.css') for x in('base','armazon/armazon','pagina/pagina','cargador/cargador')]+['/* campo de texto */',campo,L(PA+'/inicio/r01/coco/inicio.css'),L(PA+'/medir/r01/coco/medir.css')]))
W('components/bundle.js','/* @ds-bundle: {"format":4,"namespace":"Istmeno","components":[]} */\n'+L(C+'/cargador/cargador.js')+'\nwindow.Istmeno={Cargador};\n')
W('components/index.d.ts','''// Solo el Cargador tiene código; las demás piezas son HTML con clases de bundle.css.
export interface CargadorOpciones { texto: string; detalle?: string; /** velo: se ve la pantalla atrás. opaco: abrir la app. */ fondo?: "velo" | "opaco"; alCancelar?: (() => void) | null }
export interface CargadorActivo { listo(texto?: string): void; fallo(o: { titulo: string; detalle?: string; alReintentar?: () => void }): void; cerrar(): void }
export const Cargador: { abrir(o: CargadorOpciones): CargadorActivo };
''')
os.makedirs(O+'/fonts',exist_ok=True)
for w in(400,600,700): shutil.copy(f'{M}/fuentes/tipos/Archivo-{w}.ttf',O+'/fonts/')
# --- componentes
alerta=re.search(r"alerta='(.*?)'\n",L(PA+'/inicio/r01/coco/genera.py')).group(1)
aviso=lambda tono,t,d:f'<div class="aviso"{"" if tono=="error" else f" data-tono={tono}"}>{alerta}<div><b>{t}</b><span>{d}</span></div></div>'
ga='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.500 4.500 4.500L19 7.500"/></svg>'.replace('00 ',' ').replace('.500','.5')
con=lambda html,vals: re.sub(r'<input id="(\w+)"',lambda m:f'<input id="{m.group(1)}" value="{vals.get(m.group(1),"")}"',html)
def cab(baja,t,d): 
    h=re.sub(r'<h1[^>]*>.*?</h1>',f'<h1>{t}</h1>',X['cab'][0]); h=re.sub(r'(<p id="avance">).*?(</p>)',rf'\g<1>{d}\2',h); h=re.sub(r'(<svg class="jicara")( style="[^"]*")?',rf'\1 style="--baja:{baja}"',h); return '<div class="zona">'+re.sub(r' id="(fecha|avance)"','',h)+'</div>'
uni=lambda h,n:re.sub(r'\b(id|for|aria-describedby|aria-labelledby)="([^"]+)"',lambda m:f'{m.group(1)}="'+' '.join(f'{x}-{n}' for x in m.group(2).split())+'"',h)
med=lambda h,v,n:uni(con(h,v),n)
P={}
def comp(n,grupo,alto,cuerpo,guia,css='',ancho=None,js=''):
    P[n]=grupo; W(f'components/{n}/README.md',guia.strip()+'\n')
    W(f'components/{n}/preview.html',f'<!-- @dsCard group="{grupo}" height={alto}{f" width={ancho}" if ancho else ""} -->\n<!doctype html><html lang="es-MX"><head><meta charset="utf-8"><style>body{{padding:var(--ist-esp-5);background:var(--ist-s-fondo)}}{css}</style></head><body>{cuerpo}{f"<script>{js}</script>" if js else ""}</body></html>\n')
fila='.x{display:flex;flex-wrap:wrap;gap:var(--ist-esp-4);align-items:start}.x>*{flex:1 1 17rem;min-width:0;max-width:22rem}'
comp('Boton','Acciones',104,f'<div class="x"><button type="button" class="boton">Guardar</button><button type="button" class="boton"><i>{ga}</i>Guardar</button><button type="button" class="boton boton--segundo">Medir</button></div>','''Ejecuta una acción. Hay un solo botón lleno por pantalla; los demás llevan `boton--segundo`.

- Escribe un verbo del trabajo: «Guardar», «Medir», «Avanzar». Nunca «Aceptar» ni «OK».
- Fondo `ist-accion`, texto `ist-sobre-accion`, alto `ist-alto-control`, radio `ist-radio-control`.
- El icono es opcional y va en `ist-a-marca`, porque el botón es grafito.
- No lo uses para ir a otra página: eso es un `Enlace`.

```html
<button type="button" class="boton">Guardar</button>
<button type="button" class="boton boton--segundo">Medir</button>
```''',fila)
comp('Enlace','Acciones',100,'<div style="display:flex;gap:var(--ist-esp-5);flex-wrap:wrap"><a class="enlace" href="#a">Ver todas las mediciones</a><button type="button" class="enlace">Corregir esta medición</button></div>','''Lleva a otro lugar o hace algo menor. Va subrayado y en `ist-a-acento`.

- Es `<a>` si cambia de lugar y `<button class="enlace">` si hace algo aquí mismo.
- Mide al menos `ist-objetivo` de alto, aunque el texto sea chico.
- Dice a dónde va. Nunca «haz clic aquí».

```html
<a class="enlace" href="#lotes">Ver todas las mediciones</a>
```''')
comp('Aviso','Mensajes',150,'<div class="x">'+aviso('error','No pudimos entrar','Escribe otra vez tu contraseña.')+aviso('aviso','Sin señal','Lo que escribiste sigue aquí. Toca Guardar cuando vuelva.')+'</div>','''Dice qué pasó y qué sigue. Se queda visible hasta que se resuelve.

- `error`, el de base: algo falló. `data-tono="aviso"`: atención, pero se puede seguir.
- Siempre lleva icono, título y siguiente paso. El color nunca va solo.
- Quien lo usa pone `role="alert"` en el contenedor, para que se lea en voz alta al aparecer.
- Para confirmar algo que salió bien usa `Nota`.

```html
<div class="aviso" data-tono="aviso"><svg class="i">…</svg><div><b>Sin señal</b><span>Lo que escribiste sigue aquí.</span></div></div>
```''',fila)
comp('Nota','Mensajes',110,'<p class="nota" role="status">Tina 14 guardada</p>','''Confirma algo que ya pasó y se va sola a los 3.5 segundos.

- Una frase corta. Sin botones: si hay algo que decidir, usa `Aviso`.
- El contenedor existe siempre, vacío y con `role="status"`; solo cambia el texto.

```html
<p class="nota" role="status">Tina 14 guardada</p>
```''','.nota{bottom:auto;top:var(--ist-esp-5)}')
def cam(i,e,v,falta=''): return f'<div class="campo"><label for="{i}">{e}</label><div class="caja"><input id="{i}" value="{v}"{f" aria-invalid=true aria-describedby={i}-f" if falta else ""}></div>{f"<p class=falta id={i}-f>{alerta}<span>{falta}</span></p>" if falta else ""}</div>'
comp('Campo','Captura',170,'<div class="x">'+cam('c1','Nombre del lote','Espadín 01')+cam('c2','Nombre del lote','','Escribe el nombre del lote.')+'</div>','''Pide un dato de texto. La etiqueta siempre está arriba y a la vista.

- No uses el texto de ejemplo dentro del campo como etiqueta.
- El error aparece debajo, dice cómo arreglarlo y se une al campo con `aria-describedby`.
- Para números con unidad usa `Medida`.

```html
<div class="campo"><label for="lote">Nombre del lote</label><div class="caja"><input id="lote"></div></div>
```''',fila)
comp('Medida','Captura',320,'<form class="x" onsubmit="return false">'+f'<div>{med(X["medidas"][0],{"brix":"8.2","temp":"29"},"a")}</div><div>'+med(X["raro"][0],{"brix":"11.4","temp":"29"},"b")+med(X["raro"][1],{},"b")+'</div><div>'+med(X["dec"][0],{"brix":"82","temp":"29"},"c")+med(X["dec"][1],{},"c")+'</div></form>','''Captura un número con su unidad y lo compara con el anterior.

Tres respuestas, según el valor:

1. **Normal**: dice el cambio. «Bajó 2.3 desde el día 5».
2. **Raro**: avisa, pero deja guardar con «Guardar así».
3. **Imposible**: no deja guardar y propone el arreglo. «¿Quisiste escribir 8.2?»

- Abre el teclado numérico con `inputmode="decimal"` y acepta coma o punto.
- El campo empieza vacío, con el valor anterior debajo. Así nadie guarda el dato de ayer por descuido.
- Quien lo usa da los rangos. Los de esta muestra, 0 a 30 °Brix y 0 a 60 °C, son un supuesto por confirmar.''',fila+'form.x{display:flex}form.x>*{display:grid;gap:var(--ist-esp-3)}')
tare=lambda k:'<main><section><ul class="lamina">'+''.join(k)+'</ul></section></main>'
comp('Tarea','Listas',330,tare(X['tareas']),'''Una cosa por hacer hoy: qué es, por qué importa y un solo botón.

- El motivo lleva icono y texto. `error` si ya se atrasó, `aviso` si toca hoy, `info` si está listo para avanzar.
- Solo la primera tarea, la más urgente, lleva el botón lleno.
- Si el espacio no alcanza, el botón baja y el texto nunca se corta.''','main{display:block;padding:0;max-width:40rem}')
comp('Fila','Listas',235,f'<div class="x">{"".join(X["filas"])}</div>','''Abre algo de una lista. Toda la fila se toca.

- Nombre en `accion`, detalle en `chica` y, si hay, el motivo con su icono.
- `hecha` cambia el círculo a grafito sólido con ✓.
- En computadora, la fila abierta lleva `aria-current="true"`.''',fila)
comp('Etapas','Listas',228,'<main><section>'+X['etapas'][0]+'</section></main>','''Cuántos lotes hay en cada etapa, en el orden del trabajo.

- En celular son tarjetas; desde 1024 px, un recorrido vertical.
- «Por atender» solo aparece si hay algo pendiente.
- Las seis etapas vienen de la app PULZ. Falta confirmar que ISTMEÑO usa las mismas.''','main{display:block;padding:0;max-width:26rem}')
comp('Hechas','Listas',470,X['hechas'][0].replace('<details ','<details open ',1),'''Lo que ya se hizo hoy, cerrado para no estorbar.

- El título siempre dice cuántas: «Hecho hoy · 5».
- Cada una lleva hora y persona.
- Es un `<details>`: abre con teclado sin código extra.''','.hechas{max-width:26rem}')
comp('Vacio','Mensajes',330,f'<div class="x"><ul class="lamina">{X["listo"][0]}</ul><ul class="lamina">{X["vacioI"][0]}</ul></div>','''Explica por qué no hay nada y qué va a pasar.

- **Día cumplido**: el sol de cobre se mete en el agua. Úsalo cuando ya se terminó.
- **Cuenco vacío**: va en grafito, con el lugar del sol punteado. Úsalo cuando aún no hay nada.
- El cobre aparece solo si hay trabajo hecho.
- El dibujo es adorno (`aria-hidden`): el título dice lo mismo con palabras.''',fila)
comp('Grafica','Datos',330,X['evo'][0],'''Muestra cómo baja el azúcar día con día. Responde a una pregunta: ¿la tina va bien?

- La línea es gris y el punto de hoy, `ist-a-acento`: se ve primero lo que se acaba de medir.
- Un día sin medir queda como hueco punteado. Nunca se inventa el valor.
- Siempre trae la tabla con los mismos números, para quien no ve la gráfica.
- El eje empieza en cero.''','.evolucion{max-width:24rem}')
comp('Guardada','Mensajes',250,X['guardada'][0],'''Confirma lo guardado y ofrece lo que sigue.

- Muestra el dato tal como quedó, con hora y persona.
- El botón lleno es la siguiente tina, no «Aceptar».
- «Corregir esta medición» va como enlace.''','.guardada{max-width:24rem}')
comp('Carga','Mensajes',280,X['carga'][0],'''Guarda el lugar de una lista mientras llega.

- Tiene la misma forma que la lista, para que nada brinque.
- Para guardar o abrir la app usa `Cargador`.
- Con movimiento reducido se queda quieta.''','.lamina{max-width:26rem}')
comp('Cargador','Mensajes',400,'<div class="x"><button type="button" class="boton boton--segundo" data-c="g">Ver guardar</button><button type="button" class="boton boton--segundo" data-c="f">Ver un fallo</button><button type="button" class="boton boton--segundo" data-c="a">Ver abrir la app</button></div>','''Evita tocar dos veces mientras algo se guarda. El sol gira dentro del cuenco.

| Momento | Qué se ve |
|---|---|
| 0 a 0.4 s | Nada, pero ya no se puede tocar dos veces |
| Después | El símbolo girando y qué se está haciendo |
| A los 8 s | Explica la espera y deja cancelar, si se puede |
| Listo | ✓ y se cierra solo |
| Fallo | Qué pasó, qué quedó guardado, «Reintentar» y «Volver» |

- `fondo: "opaco"` solo al abrir la app: ahí las partículas llenan la pantalla. Al guardar va `velo`, discreto.
- No lo uses para cargar listas: eso es `Carga`.

```js
const c = Istmeno.Cargador.abrir({ texto: "Guardando lote 24-034" });
await guardar();
c.listo("Lote guardado");
```''',fila,js='''const K=window.Istmeno.Cargador,C={g(){const c=K.abrir({texto:"Guardando lote 24-034"});setTimeout(()=>c.listo("Lote guardado"),2600)},f(){const c=K.abrir({texto:"Guardando lote 24-034"});setTimeout(()=>c.fallo({titulo:"No se guardó el lote",detalle:"No hay señal. Lo que escribiste sigue aquí.",alReintentar:C.g}),2000)},a(){const c=K.abrir({texto:"Abriendo Producción",fondo:"opaco"});setTimeout(()=>c.cerrar(),4000)}};document.querySelectorAll("[data-c]").forEach(b=>b.onclick=()=>C[b.dataset.c]())''')
comp('Cabecera','Estructura',250,'<div class="y">'+cab(45,'Faltan 8 tareas','0 de 8 hechas')+cab(15.7,'Faltan 4 tareas','4 de 8 hechas')+cab(0,'Día cumplido','8 de 8 hechas')+'</div>','''Dice en qué pantalla estás y cuánto llevas. El sol sube con el trabajo hecho.

- El área de cobre a la vista es proporcional al avance: con la mitad hecha se ve la mitad. Se controla con `--baja`: 45 oculto, 0 completo.
- El avance también va escrito: «4 de 8 hechas».
- La ola es siempre la misma curva y llega de borde a borde.
- Una por pantalla.''','body{padding:0}.y{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1px}.zona{--d:132px!important;--margen:16px!important}.cabecera__logo{display:block!important}.cabecera__barra{position:static!important;margin-bottom:16px!important}.cabecera{padding:16px 16px 52px!important}.jicara{right:16px!important}.cabecera h1{font-size:1.5rem;line-height:1.75rem}',1170)
comp('NavegacionCelular','Estructura',110,X['nav'][0],'''Los cuatro destinos al alcance del pulgar.

- Icono y nombre, siempre juntos.
- El lugar actual lleva `aria-current="page"`: fondo grafito e icono de cobre.
- Entre 600 y 1023 px se vuelve un riel a la izquierda; desde 1024 px, `NavegacionComputadora`. Es el mismo HTML.
- Una acción como «Medir Tina 14» no va aquí: va en la pantalla.''','body{padding:0}.nav{position:static}',390)
comp('NavegacionComputadora','Estructura',520,X['nav'][0],'''La misma navegación con espacio: logo completo, cinco destinos y tu cuenta.

- Es el mismo HTML que en celular; cambia solo por el ancho, desde 1024 px.
- «Lotes» aparece desde 600 px. En celular vive dentro de «Más».
- El foco usa `ist-t-foco-sobre-marca`, porque el fondo es grafito.''','body{padding:0}.nav{height:520px}',1100)
# --- láminas de recursos, en grande
OS=dict(cs='var(--ist-a-marca)',cn='#fff'); CL=dict(cs='var(--ist-a-acento)',cn='var(--ist-t-texto)')
iso_=lambda p,c,h:L(f'{F}/{p}.svg').replace('<svg ',f'<svg style="height:{h}px;width:auto;color:{c}" ',1)
gal='.g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}.g figure{margin:0;display:grid;grid-template-rows:1fr auto;gap:12px;height:190px;padding:20px;border-radius:12px;border:1px solid var(--ist-t-linea);background:#fff}.g .d{grid-column:span 2}.g .o{background:var(--ist-s-marca);border-color:var(--ist-s-marca);color:#fff}.g figure>div{display:flex;align-items:center;justify-content:center;gap:24px;min-height:0}.g figcaption{font:var(--ist-letra-chica)}.g svg{max-width:100%}'
def fg(h,t,c=''): return f'<figure class="{c}"><div>{h}</div><figcaption>{t}</figcaption></figure>'
def lz(m,h,k): return svg(m,**k).replace('<svg ',f'<svg style="height:{h}px;width:auto" ',1)
AC,AO,GR='var(--ist-a-marca)','var(--ist-a-acento)','var(--ist-t-texto)'
comp('Logos','Marca',640,'<div class="g">'+fg(lz('horizontal',76,OS),'Horizontal sobre grafito · la principal','o d')+fg(lz('vertical',100,OS),'Vertical','o')+fg(iso_('isotipo',AC,104),'Símbolo','o')+fg(lz('horizontal',76,CL),'Horizontal sobre blanco','d')+fg(lz('vertical',100,CL),'Vertical')+fg(iso_('isotipo',AO,104),'Símbolo')+fg(iso_('jicara-entrada',AC,112),'Entrada · una vez, 2 s','o')+fg(iso_('jicara-cargando',AC,112),'Trabajando · en bucle','o')+fg(iso_('isotipo-pequeno',GR,24)+iso_('isotipo-pequeno',GR,20)+iso_('isotipo-pequeno',GR,16),'Pequeño · 24, 20 y 16 px')+fg(L(F+'/icono-app/icono-redondeado.svg').replace('<svg ','<svg style="height:104px;width:auto" ',1),'Icono de la app')+'</div>','Todas las versiones del logo de la app, en grande. Los archivos para descargar están en Assets, en los grupos Logos, Simbolo, Animacion e Icono-app.',gal,1040)
comp('Iconos','Marca',420,'<div class="g gi">'+''.join(fg(L(f'{F}/iconos/{k}.svg').replace('<svg ','<svg width="64" height="64" ',1),n) for k,n in(('inicio','Hoy'),('agave','Maguey'),('horno','Horneado'),('molino','Molienda'),('tina','Fermentación'),('alambique','Destilación'),('botella','Lotes'),('medir','Medir'),('mas','Más')))+fg(L(F+'/dibujos/dia-cumplido.svg').replace('<svg ','<svg style="height:120px" ',1),'Dibujo: día cumplido','d')+fg(L(F+'/dibujos/cuenco-vacio.svg').replace('<svg ','<svg style="height:120px" ',1),'Dibujo: cuenco vacío','d')+'</div>','Los nueve iconos y los dos dibujos, en grande. Los archivos para descargar están en Assets, en los grupos Iconos y Dibujos. Los iconos van siempre con su nombre; el equipo aún no los prueba.',gal+'.g.gi{grid-template-columns:repeat(18,minmax(0,1fr))}.gi figure{height:140px;padding:12px 4px;text-align:center;grid-column:span 2}.gi figure.d{height:220px;grid-column:span 9}',1040)
# --- portada
y=lambda x,b,a,p,f:b-a*__import__('math').sin(2*3.14159265*(x-f)/p)
def ola(b,f): return 'M480 '+f'{y(480,b,22,165,f):.1f}'+''.join(f'L{x} {y(x,b,22,165,f):.1f}' for x in range(484,964,4))+'V300H480Z'
W('components/Cover/preview.html',f'''<!-- @dsCard height=300 -->
<!doctype html><html lang="es-MX"><head><meta charset="utf-8"><style>body{{margin:0;background:var(--ist-s-fondo)}}.c{{position:relative;width:960px;height:300px;overflow:hidden}}.c>svg.f{{position:absolute;inset:0}}.t{{position:absolute;left:32px;bottom:32px;width:400px}}.t svg{{display:block;width:380px;height:auto}}.t p{{margin:16px 0 0;font:400 14px/20px var(--ist-fuente);color:var(--ist-t-texto-2)}}.g{{fill:var(--ist-s-marca)}}.s{{fill:var(--ist-a-marca)}}.o{{fill:var(--ist-a-acento)}}.k{{fill:var(--ist-cobre-200)}}.b{{fill:var(--ist-s-fondo)}}</style></head><body><div class="c">
<!-- bloques: ist-s-marca 480x300, ist-a-marca (sol), ist-a-acento, ist-cobre-200 · arreglo: un campo a sangre con el sol bajando entre olas · motivo literal: la ola del símbolo, del README «Cobre a la vista es trabajo hecho» · medidas: márgenes de ist-esp-6 -->
<svg class="f" viewBox="0 0 960 300" aria-hidden="true"><rect class="g" x="480" width="480" height="300"/><circle class="s" cx="720" cy="150" r="112"/><path class="o" d="{ola(186,40)}"/><path class="k" d="{ola(226,90)}"/><path class="g" d="{ola(264,140)}"/></svg>
<div class="t">{svg('horizontal',cs='var(--ist-a-acento)',cn='var(--ist-t-texto)')}<p>La app del equipo de la destilería. Un sol que descansa en una jícara.</p></div></div></body></html>
''')
# --- textos
n=len(P); W('README.md',f'''ISTMEÑO es la app con la que el equipo de la destilería lleva la producción del mezcal: qué toca hoy, cuánto miden las tinas y en qué etapa va cada lote. Se usa primero en el celular propio, con prisa y a veces con las manos ocupadas. Todo lo que diseñes debe contestar rápido: **¿qué sigue?**

El manual de marca completo está en Assets, grupo Manual, como PDF de 16 páginas.

## La idea

Un sol que descansa en una jícara. Tres formas sostienen todo:

- **El sol** es el trabajo del día. Sube cuando se avanza.
- **La ola** es el líquido en movimiento. Es la misma curva en el símbolo, en la tilde de la Ñ y en la cabecera.
- **El cuenco** es la jícara donde se sirve el mezcal.

## Logo

- Usa el logo horizontal. Sobre `ist-s-marca` es como mejor se ve: símbolo en `ist-a-marca` y nombre en blanco.
- Sobre blanco cambia de archivo: símbolo en `ist-a-acento` y nombre en `ist-t-texto`.
- Deja alrededor la mitad de la altura del logo.
- Alto mínimo: 24 px el horizontal y 64 px el vertical. Para el símbolo a 24 px o menos, usa `isotipo-pequeno`.
- No lo estires, inclines, recolorees ni le pongas sombra. El nombre está dibujado: no lo escribas con Archivo ni con otra letra.
- El logo de la destilería es otra pieza y no se toca.

## Color

Cobre y grafito: el metal del alambique y el carbón del horno. Solo hay tema claro.

1. **La acción principal va en `ist-accion`.** Una sola por pantalla.
2. **`ist-a-marca` vive sobre grafito.** Sobre blanco no se lee: ahí va `ist-a-acento`.
3. **Cobre a la vista es trabajo hecho.** Sube con el avance real, nunca de adorno.
4. **Ningún estado depende solo del color.** Lleva icono y texto.
5. **No hay verde.** Terminado es `ist-exito-fondo` con ✓.

Usa los tokens con papel (`ist-s-…`, `ist-t-…`, `ist-a-…`). Las escalas numeradas son su base.

## Letra

Archivo para todo. `titulo` en la pantalla, `bloque` en cada grupo, `accion` en botones y nombres, `texto` para leer, `chica` para el detalle y `etiqueta` como mínimo. Pon `font-variant-numeric: tabular-nums` en las mediciones, para compararlas en columna.

## Voz

Hablamos del trabajo, no de la app. De tú, claro y corto, como un compañero que conoce el oficio.

| Decimos | No decimos |
|---|---|
| Faltan 3 tareas | Panel de actividades |
| Medir Tina 14 | Registrar evento |
| 82 °Brix no es posible. ¿Quisiste escribir 8.2? | Valor inválido |
| Sin señal. Lo que escribiste sigue aquí. | Error de red |
| Ya mediste todas las tinas | ¡Felicidades, eres increíble! |

Usa las palabras del palenque: maguey, horneado, molienda, tina, lote. Pon siempre unidad y fecha: 8.2 °Brix, 29 °C, hoy 09:42. Sin emojis.

## Iconos

Nueve iconos propios: cuadro de 24, línea de 2, puntas redondas, un solo color. Muestran el objeto real del palenque. Van siempre con su nombre y nunca a menos de 18 px.

## Dibujos

Solo sol, ola y cuenco, en dos tonos planos. Sin personas ni caricaturas. Uno por pantalla, y solo cuando no hay contenido que mostrar.

## Forma y espacio

Radio `ist-radio-control` en todo lo que se toca. Tarjetas con línea `ist-t-linea` y `ist-sombra-1`. Todo lo que se toca mide al menos `ist-objetivo`. El foco es un anillo de 2 px: `ist-t-foco` sobre claro y `ist-t-foco-sobre-marca` sobre grafito.
''')
W('movimiento.md','''# Movimiento

Se mueve como un líquido: arranca con fuerza y se asienta suave. No rebota ni parpadea.

| Para qué | Token | Valor |
|---|---|---|
| Tocar un botón | `--ist-mov-rapido` | 160 ms |
| Que algo entre o salga | `--ist-mov-medio` | 320 ms |
| Entrada de la cabecera | `--ist-mov-entrada` | 1.6 s |
| Curva | `--ist-mov-curva` | cubic-bezier(.2, .8, .2, 1) |

- La entrada de la Jícara dura 2 s y se ve una vez, al abrir.
- Mientras la app trabaja, el sol gira en ciclos de 2.4 s.
- El enjambre de partículas llena la pantalla solo al abrir la app. Al guardar es discreto, porque pasa muchas veces al día.
- Con movimiento reducido todo queda quieto y se entiende igual.

Estos tokens están en `components/bundle.css` y son una propuesta: falta aprobarlos.
''')
W('pantallas.md','''# Pantallas y tamaños

La navegación es una sola y cambia de lugar según el ancho.

| Ancho | Navegación | Contenido |
|---|---|---|
| Menos de 600 px | Barra abajo, 4 destinos | Una columna |
| 600 a 1023 px | Riel a la izquierda, 5 destinos | Una columna, más margen |
| 1024 px o más | Barra lateral de 248 px con nombres | Dos columnas |

- Diseña primero a 390 px. Revisa también 320, 600, 834, 1024 y 1440, y el teléfono acostado.
- Con el teclado abierto se esconden la cabecera y la barra: quedan los campos y Guardar.
- Con la letra al 200 % nada se corta ni se sale.
- Cada pantalla resuelve sus casos: vacío, cargando, sin señal, error y nombres largos.

## Qué está decidido y qué falta

| Pieza | Estado |
|---|---|
| Nombre, símbolo, paleta, letra, tema claro, sin verde, dibujos abstractos | Decidido |
| Cargador completo al abrir y discreto al guardar | Decidido |
| Medidas, radio, sombras y tiempos | Propuesta |
| Voz, espacio libre y tamaños mínimos del logo | Propuesta |
| Iconos | Propuesta: el equipo aún no los prueba |
| Rangos normales de °Brix y temperatura | Supuesto por confirmar |
| Las seis etapas de producción | Supuesto por confirmar |
| Colores de imprenta | Falta definirlos con una prueba |

Las pantallas se revisaron en Chromium, con contraste, teclado, foco y letra grande. Falta probar en un teléfono real, en Safari, con lector de pantalla y con el equipo.
''')
# --- recursos
R=M+'/fuentes/sistema/recursos'; os.makedirs(R)
G={}
def rec(gr,nombre,src=None,txt=None):
    d=f'{R}/{gr}'; os.makedirs(d,exist_ok=True)
    if src: shutil.copy(src,f'{d}/{nombre}')
    else: open(f'{d}/{nombre}','w').write(txt)
    G.setdefault(gr,[]).append(nombre)
def enc(modo):
    s=svg(modo,cs=H('a-marca'),cn='#FFFFFF'); x,yy,w,h=[float(v) for v in re.search(r'viewBox="([^"]+)"',s).group(1).split()]; m=h/2 if modo=='horizontal' else h/3
    return re.sub(r'viewBox="[^"]+"',f'viewBox="{x-m:.1f} {yy-m:.1f} {w+2*m:.1f} {h+2*m:.1f}"',s).replace('<path',f'<rect x="{x-m:.1f}" y="{yy-m:.1f}" width="{w+2*m:.1f}" height="{h+2*m:.1f}" fill="{H("s-marca")}"/><path',1)
for m in('horizontal','vertical'):
    rec('Logos',f'logo-{m}-en-grafito.svg',txt=enc(m)); rec('Logos',f'logo-{m}-sobre-claro.svg',F+f'/logo-{m}-sobre-claro.svg'); rec('Logos',f'logo-{m}-sobre-oscuro.svg',F+f'/logo-{m}-sobre-oscuro.svg')
rec('Logos','nombre-grafito.svg',txt=svg('nombre',cs=H('t-texto'),cn=H('t-texto')))
iso,peq=L(F+'/isotipo.svg'),L(F+'/isotipo-pequeno.svg')
for nn,c in(('cobre-claro',H('a-marca')),('cobre-oscuro',H('a-acento')),('grafito',H('t-texto')),('blanco','#FFFFFF')): rec('Simbolo',f'isotipo-{nn}.svg',txt=iso.replace('currentColor',c)); rec('Simbolo',f'isotipo-pequeno-{nn}.svg',txt=peq.replace('currentColor',c))
for a in('jicara-entrada','jicara-cargando'): rec('Animacion',a+'-cobre-oscuro.svg',txt=L(f'{F}/{a}.svg').replace('currentColor',H('a-acento'))); rec('Animacion',a+'-cobre-claro.svg',txt=L(f'{F}/{a}.svg').replace('currentColor',H('a-marca')))
for f in sorted(os.listdir(F+'/icono-app')): rec('Icono-app',f,f'{F}/icono-app/{f}')
for f in('inicio','agave','horno','molino','tina','alambique','botella','medir','mas'): rec('Iconos',f+'.svg',txt=L(f'{F}/iconos/{f}.svg').replace('currentColor',H('t-texto')))
for f in('dia-cumplido','cuenco-vacio'): rec('Dibujos',f+'.svg',f'{F}/dibujos/{f}.svg')
for f in('inicio-celular','inicio-computadora','medir-celular','medir-computadora'): rec('Pantallas',f+'.png',f'{M}/fuentes/capturas/{f}.png')
rec('Manual','istmeno-manual-de-marca.pdf',M+'/fuentes/istmeno-manual-de-marca.pdf')
gl={'Logos':'El logo completo, en vectores y en PNG. `en-grafito` trae su fondo y su espacio libre: es la opción segura. `sobre-oscuro` tiene el nombre en blanco y sin fondo, por eso aquí casi no se ve: ponlo solo sobre grafito. `sobre-claro` es para fondos blancos. Los colores van fijos.',
'Simbolo':'La Jícara sola, para cuando ISTMEÑO ya se leyó cerca. `cobre-claro` y `blanco` van sobre grafito; `cobre-oscuro` y `grafito`, sobre blanco. Usa `pequeno` a 24 px o menos: abre la separación entre las piezas.',
'Animacion':'El símbolo en movimiento. `entrada` se ve una vez, 2 s. `cargando` se repite cada 2.4 s. Respetan el movimiento reducido.',
'Icono-app':'El icono para instalar la app. `icono` es cuadrado, para que el teléfono recorte las esquinas. `favicon` usa el símbolo pequeño.',
'Iconos':'Iconos de trabajo en `ist-t-texto`. Para cambiar su color dentro de la app, pégalos como SVG y usa `currentColor`. Siempre con su nombre al lado.',
'Dibujos':'Para pantallas vacías. `dia-cumplido` cuando ya se terminó; `cuenco-vacio` cuando aún no hay nada.',
'Pantallas':'Cómo se ve todo junto. Los datos y nombres son inventados.','Manual':'Manual de marca, 16 láminas en PDF.'}
for k,t in gl.items(): W(f'assets/{k}/README.md',t+'\n')
json.dump(G,open(R+'/grupos.json','w'))
print(n,'componentes',len(color),'colores',sum(map(len,G.values())),'recursos')
