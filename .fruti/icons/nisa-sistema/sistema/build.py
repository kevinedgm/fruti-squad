# Sistema de diseño Nisa Nabani. Uso: python3 build.py <icons de lucide-static> [transcripción con los ids de las subidas]
# Hereda valores de ../nabi-design-system (NisaLab) y estilos de ../shell-header-r02. Salida: project/ y assets-subir.json
import os,sys,json,re,shutil,subprocess,copy
D=os.path.dirname(os.path.abspath(__file__));os.chdir(D);LU=os.path.abspath(sys.argv[1]);R='..';P='project'
subprocess.run([sys.executable,'../shell-header-r02/gen.py',LU],check=True)
SH=open('../shell-header-r02/header.html').read();CSS=re.search(r'<style>(.*?)</style>',SH,re.S)[1]
dat=re.search(r'<script>const L=(.*?),M=(\[.*?\]),C=(\{.*?\}),R=(\[.*?\]),AR=(\{.*?\});',SH,re.S)
L,M,C,REG,AR=[json.loads(x) for x in dat.groups()]
if os.path.exists(P+'/components'): shutil.rmtree(P+'/components')
def W(f,t): f=P+'/'+f;os.makedirs(os.path.dirname(f),exist_ok=True);open(f,'w').write(t)
FU='https://fonts.googleapis.com/css2?family=Google+Sans+Code:wght@400;500;600&family=Poppins:wght@400;500;600;700&display=swap'
def pre(grupo,h,w,cuerpo,css='',pad=24): return f'<!-- @dsCard group="{grupo}" height={h} width={w} -->\n<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="{FU}"><style>{CSS}\nbody{{padding:{pad}px}}{css}</style></head><body>{cuerpo}</body></html>'
def S(k,n=22): return f'<svg width="{n}" height="{n}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{L[k]}</svg>'
I=lambda k,n=None:f'<img src="{C.get(k) or AR[k]}" alt=""'+(f' width="{n}" height="{n}"' if n else '')+'>'
placa=lambda i:f'<span class="placa" aria-hidden="true">{i}</span>'
pri=lambda t,m=True:f'<button type="button" class="b pri">{S("plus") if m else ""}<span class="bt">{t}</span></button>'
sg=lambda i,t:f'<button type="button" class="b seg">{S(i)}<span class="bt">{t}</span></button>'
def cab(ru,ic,t,d='',a=''):
    r=f'<div class="ruta"><nav aria-label="Ruta de {t}"><ol>'+''.join(f'<li{" class=pa" if i==len(ru)-1 else ""}><a href="#">{x}</a></li>' for i,x in enumerate(ru))+'</ol></nav></div>' if ru else ''
    return f'<header class="cab">{r}<div class="fila">{placa(ic)}<div class="tx"><h1>{t}</h1>{f"<p>{d}</p>" if d else ""}</div>{f"<div class=acc>{a}</div>" if a else ""}</div></header>'
# ---------- valores
T=json.load(open('../nabi-design-system/tokens.json'));T['name']='Nisa Nabani';T['version']=1
fuera={'area-agricolas','area-ambiental','area-agave','area-farmacia','area-consultoria','area-aguas','area-alimentos','area-bebidas'}
T['color']['tokens']=[t for t in T['color']['tokens'] if t['name'] not in fuera]
def usa(n,u):
    for t in T['color']['tokens']:
        if t['name']==n: t['usage']=u;return
    raise KeyError(n)
usa('primary','Azul de Nisa Nabani. Acción principal sobre fondo claro, enlaces, módulo activo del menú y cuerpo de los íconos. Blanco encima: 13.1:1.')
usa('primary-hover','Azul al pasar el cursor e inicio de la franja del header.')
usa('primary-soft','Sección activa del menú, fila seleccionada e iniciales de usuario. «primary» encima: 11.2:1.')
usa('pera','Acento lima. En la franja, la única acción principal; en los íconos, un detalle. Texto «text» encima: 10.2:1. Nunca como texto sobre blanco ni como fondo repetido.')
T['color']['tokens']+=[{'name':n,'value':v,'usage':u} for n,v,u in(
 ('franja','#0A3690','Final del degradado de la franja: linear-gradient(100deg, primary-hover, franja). Blanco encima: 10.8:1.'),
 ('on-franja','#DCE5FA','Ruta y descripción sobre la franja. 8.6:1 en el punto más claro.'),
 ('franja-borde','#9DB2EA','Contorno del botón secundario y flechas de la ruta sobre la franja. 5.1:1.'),
 ('icono-menu','#4A5B8C','Íconos de línea inactivos del menú. 6.6:1 sobre blanco.'),
 ('icono-pestana','#6F8FD6','Pestaña de los íconos de carpeta, separador y hoja. Solo dentro del ícono.'))]
exec(open('../estetica-r01/valores.py').read())
os.makedirs(P,exist_ok=True);W('tokens.json',json.dumps(T,ensure_ascii=False,indent=1))
# ---------- estética: nisa.css, guía y piezas base (../estetica-r01)
sys.dont_write_bytecode=True
import importlib.util as iu
def carga_(n,f): sp=iu.spec_from_file_location(n,f);m=iu.module_from_spec(sp);sp.loader.exec_module(m);return m
est=carga_('est','../estetica-r01/gen.py')
est.todo(T,C['s-bitacora-bebidas'],L);ND=lambda g,h,w,x,c='':f'<!-- @dsCard group="{g}" height={h} width={w} -->\n'+est.pag(T,'Nisa Nabani',x,'body{padding:24px;box-sizing:border-box}'+c)
W('components/Estetica/preview.html','<!-- @dsCard group="Fundamentos" height=4000 width=1112 -->\n'+open('../estetica-r01/guia.html').read());shutil.copy('../estetica-r01/ESTETICA.md',P+'/estetica.md');W('components/Estetica/README.md','''# Estetica

Guía visual: todos los colores, letras, esquinas, sombras, espacios y piezas base, dibujados con `nisa.css`.

- La receta y las medidas por pieza están en la sección «Estética de Nisa Nabani» (`estetica.md`).
- El código listo para usar es `nisa.css`.
- Folios, personas y resultados son inventados.
''');shutil.copy('../estetica-r01/nisa.css',P+'/nisa.css')
FL='.f{display:flex;flex-wrap:wrap;gap:12px;align-items:center}.f+.f{margin-top:16px}'
W('components/Boton/preview.html',ND('Controles',250,760,f'<div class="nn-tarjeta"><div class="f">{est.BT}</div><div class="f"><button class="nn-b principal" disabled style="opacity:.55;cursor:default">No disponible</button><button class="nn-b principal">{est.MAS}Con ícono</button></div></div>',FL))
W('components/Boton/README.md',"""# Boton

`nn-b`, con `principal` o `peligro`. Medidas y colores: ver «Botones» en la sección Estética.

- Una acción principal por vista. Dice verbo y objeto: «Dar visto bueno», «Registrar muestra».
- `peligro` solo para lo que no se puede deshacer, y siempre dentro de una confirmación.
- El lima no se usa fuera del header.
- 44 px de alto; con la clase `alto`, 48, cuando va junto a un campo.
- Al cargar conserva su ancho: ver Carga.
""")
W('components/Campo/preview.html',ND('Controles',250,1000,f'<div class="nn-tarjeta"><div style="display:grid;gap:18px;grid-template-columns:repeat(auto-fit,minmax(190px,1fr))">{est.CA}</div></div>'))
W('components/Campo/README.md',"""# Campo

`nn-campo` con un `<span>` para el nombre y `nn-c` para el control. Medidas: ver «Campos» en la sección Estética.

- **Medición:** clase `valor`. Google Sans Code 18, a la derecha. Usa `inputmode="decimal"` y acepta coma o punto.
- **Error:** `aria-invalid="true"` y un `nn-error` unido con `aria-describedby`. Dice qué se espera: «Debe estar entre 0 y 100».
- **Calculado:** `nn-calculado`, en un `<output>`. No recibe el foco.
- La unidad va junto al nombre o dentro, a la derecha.
""")
W('components/TablaResultados/preview.html',ND('Datos',300,900,f'<div class="nn-tarjeta" style="padding:0;overflow:auto" tabindex="0" role="region" aria-label="Resultados">{est.TA}</div>'))
W('components/TablaResultados/README.md',"""# TablaResultados

`nn-tabla` dentro de una `nn-tarjeta` sin relleno. Medidas: ver «Tablas y listas» en la sección Estética.

- Resultados a la derecha, con los decimales del método, para que el punto quede en columna.
- La unidad acompaña al resultado en `nn-uni`.
- Por debajo del límite se escribe `<0.10`, nunca 0. `---` es solo «no se solicitó».
- El estado lleva ícono y palabra.
- En celular la tabla se desliza de lado; una captura larga pasa a un bloque por parámetro (ver Bitacora).
""")
W('components/ResultadoAnalisis/preview.html',ND('Datos',230,760,f'<div class="g">'+''.join(f'<div class="nn-panel"><h3 class="nn-h3">{n}</h3><p style="margin:4px 0 8px;font:var(--nn-t-valor-grande);color:var(--nn-{c})">{v} <span class="nn-uni">{u}</span></p>{e}</div>' for n,v,u,c,e in(('Alcohol','46.30','% vol.','primary',f'<span class="nn-es conforme">{est.OK}Cumple</span>'),('Furfural','6.20','mg/100 mL','fuera-texto',f'<span class="nn-es fuera">{est.X}Fuera de límite</span>')))+'</div>','.g{display:grid;gap:16px;grid-template-columns:repeat(auto-fit,minmax(250px,1fr))}'))
W('components/ResultadoAnalisis/README.md',"""# ResultadoAnalisis

El resultado principal de un parámetro, en un `nn-panel`.

- Valor en `valor-grande`; unidad en `unidad`; nombre en `grupo`.
- Fuera del límite cambia el color del valor y además lo dice la etiqueta.
- Igual al límite cumple: ver EvaluacionNorma.
""")
W('components/IdMuestra/preview.html',ND('Datos',110,640,'<div class="f">'+''.join(f'<span class="i"><span class="nn-suave">{a}</span> <b>{b}</b></span>' for a,b in(('Muestra','EJ-0118'),('Informe','EJ-INF-0042')))+'</div>',FL+'.i{display:inline-flex;gap:10px;align-items:center;min-height:44px;padding:4px 14px;border:1px solid var(--nn-border);border-radius:var(--nn-radius-lg);background:#fff}.i b{font:var(--nn-t-folio);color:var(--nn-primary)}'))
W('components/IdMuestra/README.md',"""# IdMuestra

Folio con su nombre, para no confundir dos números distintos.

- Nombre en `ayuda`; folio en `folio`, azul.
- «Folio NisaNabani» y «Folio de ingreso» siempre llevan su nombre.
- Los folios de las muestras son inventados.
""")
_o=open('../nabi-design-system/components/EstadoMuestra/preview.html').read();_p=re.findall(r'<span class="et" style="color:var\(--(\w+),#\w+\)">(<svg.*?</svg>)(No pagada|Pago parcial|Pagada)</span>',_o);_u=re.search(r'<span class="ur">(<svg.*?</svg>)Urgente',_o)[1];assert len(_p)==3
W('components/PagoPrioridad/preview.html',ND('Datos',100,640,'<div class="f">'+''.join(f'<span class="et" style="color:var(--nn-{c})">{i}{t}</span>' for c,i,t in _p)+f'<span class="et" style="background:var(--nn-pera);border-color:transparent;color:var(--nn-primary)">{_u}Urgente</span></div>',FL+'.et{display:inline-flex;gap:6px;align-items:center;padding:3px 11px 3px 8px;border:1.5px solid;border-radius:8px;background:#fff;font:var(--nn-t-estado)}.et svg{width:16px;height:16px}'))
W('components/PagoPrioridad/README.md',"""# PagoPrioridad

Pago y urgencia de una muestra. Tienen otra forma para no confundirse con EstatusMuestra, que va en píldora.

| Etiqueta | Color | Cuándo |
|---|---|---|
| No pagada | `fuera` | Sin pagos registrados |
| Pago parcial | `alerta` | Queda saldo |
| Pagada | `conforme` | Saldo en cero |
| Urgente | `pera` con texto `primary` | Va primero |

Cortesía es un estatus de la muestra: ver EstatusMuestra.
""")
# ---------- app shell
def shell(h,w,ruta,extra=''): return f'<!-- @dsCard group="App shell" height={h} width={w} -->\n'+SH.replace('let H=location.hash.slice(2);',f"let H=location.hash.slice(2)||'{ruta}';{extra}")
W('components/AppShell/preview.html',shell(820,1360,'s/6-2'))
W('components/AppShell/README.md','''# AppShell

Marco de todas las pantallas: menú lateral, header, barra fija y contenido. La muestra funciona: abre módulos y secciones, pliega el menú y baja por la tabla.

- **Rejilla:** margen de 16 px, menú de `menu-ancho`, separación de 16 px y contenido. Plegado, el menú mide `menu-plegado`.
- **Orden:** menú, header, contenido. El azul del header se difumina 260 px por detrás del contenido, así todo se lee como una sola pieza.
- **Alineación:** el texto del header y el contenido comparten el mismo margen: 32 px en computadora, 16 px en celular.
- **Tableta y celular** (`corte-cajon`, 900 px): el menú es un cajón. Se cierra con X, Esc o tocando fuera; el foco entra al cajón y vuelve al botón.
- **Al cambiar de página:** el foco va al título y cambia el nombre de la pestaña.
- **Quien lo usa aporta:** logo, usuario, sucursal, página activa, título, descripción opcional y acciones.

Logo, personas, folios, descripciones y acciones son ejemplos.
''')
W('components/AppShellCelular/preview.html',shell(800,390,'s/6-2'))
W('components/AppShellCelular/README.md','''# AppShellCelular

El mismo AppShell a 390 px. No es otro componente: el código es uno solo.

- La ruta muestra solo el nivel anterior, para volver con un toque.
- La acción principal ocupa el ancho y va primero; la secundaria queda en su ícono con `aria-label`.
- La barra fija lleva menú, ícono, título y acción principal en ícono.
- Botones de 44 px o más.
''')
v=lambda t,x:f'<section><h2 class="v">{t}</h2><div style="--di:84px">{x}</div><div style="height:92px"></div></section>'
VC='.v{font:600 15px/22px Poppins,sans-serif;color:var(--mu);margin:0 0 10px}section+section{margin-top:28px}'
W('components/HeaderPagina/preview.html',pre('App shell',1290,1100,
 v('Principal',cab([], S('house'),'Hola','Jueves, 31 de diciembre de 2026',pri('Ver muestras de hoy',False)))+
 v('Módulo',cab(['Principal'],I('m-aguas-alimentos'),'Aguas y alimentos','Recepción, bitácoras y fichas de aguas, alimentos y suelos.'))+
 v('Sección',cab(['Principal','Aguas y alimentos'],I('s-recepcion-muestras'),'Recepción de muestras','Muestras que llegan al laboratorio.',sg('printer','Imprimir etiquetas')+pri('Registrar muestra')))+
 v('Registro',cab(['Principal','Calidad','Registros de calidad'],I('r-gases'),'Consumo de gases','',sg('printer','Imprimir')+pri('Nuevo registro'))),VC))
W('components/HeaderPagina/README.md','''# HeaderPagina

Dice dónde estás y qué puedes hacer aquí. Es la misma pieza en todos los niveles.

| Nivel | Ícono | Ruta |
|---|---|---|
| Principal | Casa, de línea | No lleva |
| Módulo | Carpeta | Principal |
| Sección | Separador | Principal › Módulo |
| Registro | Hoja | Principal › Módulo › Sección |

- **Franja:** `linear-gradient(100deg, primary-hover, franja)`, `radius-2xl`, solo arriba. Abajo se difumina.
- **Ruta:** termina en el nivel de arriba. El título ya dice dónde estás; repetirlo sobra.
- **Título:** `titulo-header` en blanco, el mismo nombre que en el menú. Es el único `h1`.
- **Descripción:** opcional, una línea en `on-franja`. Si solo repite el título, no va.
- **Acciones:** una principal en `pera` con verbo y objeto («Registrar muestra») y como máximo una secundaria con contorno `franja-borde`. Las demás van en el contenido.
- El azul es sólido detrás del texto y se disuelve hacia abajo, por detrás del contenido. `--di` es el largo del difuminado: 260 px, 200 px en celular.
- Sobre el difuminado solo van tarjetas o tablas con fondo blanco, nunca texto suelto.
''')
W('components/BarraFija/preview.html',pre('App shell',112,1000,f'<div class="mini ve">{placa(I("s-recepcion-muestras"))}<b>Recepción de muestras</b>{pri("Registrar muestra")}</div>','.mini{position:relative;left:0!important;right:0;border-radius:18px}'))
W('components/BarraFija/README.md','''# BarraFija

Versión de una línea del header. Aparece cuando la franja sale de la pantalla.

- Lleva ícono, título y solo la acción principal. En celular agrega el botón de menú.
- Mientras está escondida no recibe foco (`visibility: hidden`).
- Con movimiento reducido aparece sin deslizarse.
- Reserva `scroll-padding-top` de 88 px para que no tape lo que recibe el foco.
''')
m6=next(m for m in M if m['id']=='6')
def op(k,t,cls='',cur='',f=True): return f'<li><a class="mi {cls}" href="#"{cur}><span class="o">{S(k)}</span><span class="t">{t}</span>{"<span class=f>"+S("chevron-right",18)+"</span>" if f else ""}</a>'
mb=next(m for m in M if m['id']=='3');mc=next(m for m in M if m['id']=='14')
menu='<aside class="men" aria-label="Menú de ejemplo"><nav aria-label="Módulos"><ul>'+op('house','Principal',f=False)+'</li>'+op(mb['l'],mb['n'])+'</li>'+op(m6['l'],m6['n'],'en')+'<ul class="sub">'+''.join(f'<li><a class="mi" href="#"{" aria-current=page" if i==0 else ""}>{S(s["l"])}<span>{s["n"]}</span></a></li>' for i,s in enumerate(m6['s']))+'</ul></li>'+op(mc['l'],mc['n'])+'</li></ul></nav><div class="yo"><i aria-hidden="true">L</i><div><b>Laura M.</b><span>Sucursal de ejemplo</span></div></div></aside>'
W('components/MenuLateral/preview.html',pre('App shell',640,356,menu,'.men{position:static;height:auto;width:308px;transform:none!important;visibility:visible!important;border-radius:24px}'))
W('components/MenuLateral/README.md','''# MenuLateral

Módulos y, dentro del módulo abierto, sus secciones. Nunca un tercer nivel.

- **Inactivo:** ícono de línea en `icono-menu`, sin fondo. Un fondo de color en cada opción hace que ninguna destaque.
- **Módulo activo:** cuadro `primary` con el ícono en `pera` y nombre en 600.
- **Sección activa:** fondo `primary-soft`, nombre en 600 y `aria-current="page"`.
- **Al pasar el cursor:** fondo #F1F4FB.
- **Plegado:** solo íconos de módulo, cada uno con `aria-label` y `title`.
- El ícono se busca por número en `iconos.json`, no por nombre: hay nombres repetidos.
''')
W('components/PlacaIcono/preview.html',pre('Íconos',136,560,'<div class="fr">'+placa(S('house'))+''.join(placa(I(k)) for k in('m-calidad','s-bitacora-aguas','r-destilacion'))+'</div>','.fr{display:flex;gap:16px;padding:20px;border-radius:24px;background:linear-gradient(100deg,var(--n1),var(--n2))}.fr .placa{width:64px;height:64px}.fr .placa img{width:52px;height:52px}body{padding:16px}'))
W('components/PlacaIcono/README.md','''# PlacaIcono

Cuadro blanco que lleva el ícono sobre la franja.

- **Por qué existe:** el azul del ícono casi iguala al de la franja (1.1:1) y se perdería.
- El ícono a color llena la placa: 64 px en una de 80. La casa de Principal va en línea, a 36 px.
- Solo se usa sobre la franja. En tarjetas blancas el ícono va directo.
- Es decorativa (`aria-hidden`): el título ya dice el nombre.
''')
W('components/TarjetaAcceso/preview.html',pre('Datos',152,1000,'<ul class="g">'+''.join(f'<li><a class="k" href="#">{I("s-"+s["l"])}{s["n"]}</a></li>' for s in m6['s'][:3])+'</ul>'))
W('components/TarjetaAcceso/README.md','''# TarjetaAcceso

Entrada a una sección desde la portada de su módulo.

- Ícono a color de 56 px y nombre en 600. Toda la tarjeta es el enlace.
- `surface`, borde `border`, `radius-xl` y `shadow-tarjeta`. Al pasar el cursor, el borde cambia a `primary`.
- Columnas de 270 px como mínimo; en celular, una sola.
''')
FO=[('m-aguas-alimentos','Carpeta','Módulo'),('s-bitacora-aguas','Separador','Sección'),('r-agua','Hoja','Registro')]
W('components/IconosColor/preview.html',pre('Íconos',620,1000,'<div class="fo">'+''.join(f'<div>{I(k,72)}<p><b>{a}</b>{b}</p></div>' for k,a,b in FO)+'</div><h2 class="v">Módulos</h2><div class="ii">'+''.join(I(m['c'],52) for m in M)+'</div><h2 class="v">Secciones</h2><div class="ii">'+''.join(I(k,52) for k in C if k[0]=='s')+'</div><h2 class="v">Registros</h2><div class="ii">'+''.join(I(k,52) for k in C if k[0]=='r')+'</div>',VC+'.v{margin:20px 0 8px}.fo{display:flex;gap:36px;flex-wrap:wrap}.fo div{display:flex;gap:12px;align-items:center}.fo b{display:block;color:var(--az)}.ii{display:flex;flex-wrap:wrap;gap:12px 14px}'))
W('components/IconosColor/README.md','''# IconosColor

62 dibujos a color: 11 módulos, 45 para las 51 secciones y 6 registros. Los archivos están en los grupos «Módulos», «Secciones» y «Registros».

- **La forma dice el nivel:** carpeta es módulo, separador es sección, hoja es registro.
- **El dibujo blanco dice la tarea:** charola, recepción; libreta, bitácora; tabla, ficha; hoja escrita, documento.
- **El lima dice el producto o el estado.** Un solo acento por ícono.
- Desde 24 px y siempre con el nombre al lado. En el menú no se usan: ahí van los de línea.
''')
ln=[];[ln.append(k) for m in M for k in [m['l']]+[s['l'] for s in m['s']] if k not in ln]
W('components/IconosMenu/preview.html',pre('Íconos',210,1000,'<div class="ii">'+''.join(S(k,24) for k in ln)+'</div>','.ii{display:flex;flex-wrap:wrap;gap:24px 26px;color:var(--az)}'))
W('components/IconosMenu/README.md',f'''# IconosMenu

{len(ln)} íconos de línea para el menú lateral.

- Lienzo de 24, trazo 2, puntas redondas. Desde 20 px.
- Toman el color del texto (`currentColor`): no hay versión para el estado activo.
- 39 vienen de Lucide (licencia ISC); el resto son propios.
- `assets/Modulos/iconos.json` dice cuál le toca a cada número de módulo y sección.
''')
import importlib.util as iu
_d=os.getcwd();_s=iu.spec_from_file_location('es','../estatus-r01/gen.py');es=iu.module_from_spec(_s);_s.loader.exec_module(es);os.chdir(_d)
W('components/EstatusMuestra/preview.html',pre('Datos',150,1000,'<div class="fe">'+''.join(map(es.et,es.ST))+'</div><div class="fe" style="margin-top:20px;color:var(--az)">'+''.join(es.svg(k,' width="28" height="28"') for k in es.ST)+'</div>','.fe{display:flex;flex-wrap:wrap;gap:12px 16px}.e{display:inline-flex;gap:7px;align-items:center;border-radius:99px;padding:4px 13px 4px 9px;font-weight:500;font-size:14px;line-height:22px}.e svg{width:18px;height:18px}'))
W('components/EstatusMuestra/README.md','''# EstatusMuestra

Los seis valores del filtro de estatus del sistema. Aprobado el 31 de diciembre de 2026.

| Valor | Estatus | Texto | Fondo |
|---|---|---|---|
'''+''.join(f'| {k} | {v[1]} | `{v[2]}` | `{v[3]}` |\n' for k,v in es.ST.items())+'''
- Siempre ícono y palabra. A 18 px en etiquetas y filtros.
- «Todos» es una opción del filtro, no un estatus.
''')
W('components/DocumentosMuestra/preview.html','<!-- @dsCard group="Datos" height=780 width=1330 -->\n'+open('../documentos-r05/documentos.html').read().replace('</style>','main>header,.ot{display:none}main{padding:24px 16px;gap:24px}</style>',1))
W('components/DocumentosMuestra/README.md','''# DocumentosMuestra

Dice si el informe, la enmienda y las traducciones de una muestra ya se generaron y ya se enviaron por correo. Aprobado el 2026-12-31.

| Estado | Peso visual | Regla |
|---|---|---|
| Sin generar | El más fuerte: hoja punteada blanca sobre terracota | Se pidió y no tiene fecha de generado |
| No enviado | Medio: hoja con sobre rojo tachado, sobre amarillo | Generado sin fecha de envío |
| Enviado | Bajo: hoja con sobre azul y palomita, sin fondo | Tiene fecha de envío |

- Una columna por documento. `---`: no se solicitó.
- En la tabla, solo íconos: el dibujo dice el estado y el título de la columna, el documento. El nombre va en `title` y `aria-label`.
- La hoja dice si el documento existe; el sobre, si salió el correo.\n- Azul es enviado y amarillo es no enviado, como en la tabla actual del laboratorio.\n- Traducciones: hasta tres, un ícono por idioma, siempre en el mismo orden.
- Al tocar se abre el detalle: cada traducción cuelga del informe o de la enmienda de donde sale, con su acción.
- El consumidor provee, por documento: si se pidió, fecha de generado y fecha de envío; en traducciones, además, idioma y origen.
''')
CV=open('../cargas-overlays-r02/cargas-overlays.html').read()
def parte(g,h,quita): return f'<!-- @dsCard group="{g}" height={h} width=1140 -->\n'+CV.replace('</style>',f'main>header,#{quita}{{display:none}}main{{padding:24px 16px}}</style>',1)
W('components/Carga/preview.html',parte('Avisos y diálogos',900,'s-ventanas'))
W('components/Carga/README.md','''# Carga

Seis formas de esperar, según cuánto dura y qué se sabe. Aprobado el 31 de diciembre de 2026; reemplaza al símbolo Colonia.

| Espera | Se muestra |
|---|---|
| 0 a 0.3 s | Nada |
| 0.3 a 2 s | Silueta en tablas y fichas, línea en el header o carga en el botón |
| 2 a 10 s | Matraz con texto, o avance si se conoce |
| Más de 10 s | Avance que se puede mandar a segundo plano; un aviso al terminar |

- El texto dice qué se carga: «Abriendo bitácora», no «Cargando».
- El botón conserva su ancho e ignora el segundo clic.
- La zona que carga lleva `aria-busy`; el avance, `role="progressbar"` con su valor.
- Con movimiento reducido todo queda quieto y el texto informa.
''')
W('components/Ventanas/preview.html',parte('Avisos y diálogos',1180,'s-cargas'))
W('components/Ventanas/README.md','''# Ventanas

Lo que se abre encima de la página. Aprobado el 31 de diciembre de 2026.

| Pieza | Cuándo | Se cierra con |
|---|---|---|
| Ventana de trabajo | Capturar algo corto | Cerrar, Cancelar, Esc; si hay datos, pregunta |
| Diálogo de mensaje | Decidir algo o enterarse antes de seguir: ver `DialogoMensaje` | La salida o Esc |
| Panel lateral | Consultar un registro | Cerrar, Esc, clic fuera |
| Búsqueda | Llegar a un folio con «/» | Elegir, Esc, clic fuera |
| Menú de fila y filtro | Acciones u opciones | Elegir, Esc, clic fuera |
| Ayuda breve | Explicar un término | Esc, clic fuera |
| Aviso | Resultado de una acción | Solo, a los 6 s; 10 s con «Deshacer» |
| Proceso largo | Avance conocido | «Seguir trabajando» no lo detiene |

- `<dialog>` y `popover` nativos: el navegador encierra el foco, atiende Esc y lo devuelve.
- Nunca una ventana sobre otra: la duda de descartar aparece en el pie de la misma ventana.
- El aviso se pausa con el puntero o el foco y se mueve dentro de la ventana abierta; fuera quedaría sin poder tocarse.
- Hasta 600 px las ventanas suben desde abajo y los avisos van arriba. Los diálogos de mensaje quedan al centro.
- **Header:** placa blanca con ícono, título y folio. Nada más; el estatus se agrega solo al consultar. El azul se difumina por detrás del contenido, igual que en las páginas (aprobado el 1 de enero de 2027).
- El contenido va en una hoja blanca. Ahí dentro van el cliente, las instrucciones y, al final, el código del formato.
- Header rojo solo si la ventana captura algo y la acción no se puede deshacer. Para solo confirmar va `DialogoMensaje`. La búsqueda no lleva header: ahí manda el campo.
- Al desplazar, el header baja a 72 px y conserva el folio. Solo si sobran más de 170 px de contenido, para que no rebote.
- `EvaluacionNorma` conserva su header: ahí va la gráfica del análisis.
- Entrada de 260 ms; velo `rgba(2,20,60,.5)` con desenfoque de 3 px; radio 24.
''')
# ---------- diálogos de mensaje (../mensajes-r04)
MJ=json.load(open('../mensajes-r04/mensajes.json'));cl={'azul':'','exito':' exito','alerta':' alerta','error':' error','fin':' error'}
def msj(m,i=None):
    d=i is not None;se=open(f"../mensajes-r04/svg/{m['senal']}.svg").read();tx=re.sub(r'<span class="n"( data-seg)?>(.*?)</span>',r'<b\1>\2</b>',m['texto'])
    f=lambda k:' autofocus' if d and (m.get('foco','si')==k) else ''
    c=se+(f'<h2 id="m{i}t">' if d else '<h2>')+m['titulo']+'</h2><div'+(f' id="m{i}d"' if d else '')+'>'+(f'<p class="nn-clave">{m["clave"]}</p>' if m.get('clave') else '')+f'<p>{tx}</p></div><div class="nn-mp"><button class="nn-b" data-x{f("no")}>{m["no"]}</button><button class="nn-b {"peligro" if m["tipo"]=="fin" else "principal"}" data-x{f("si")}>{m["si"]}</button></div>'
    return f'<dialog class="nn-mensaje{cl[m["tipo"]]}" id="m{i}" role="alertdialog" aria-labelledby="m{i}t" aria-describedby="m{i}d">{c}</dialog>' if d else f'<div class="nn-mensaje{cl[m["tipo"]]}" style="width:100%;margin:0" inert>{c}</div>'
W('components/DialogoMensaje/preview.html',ND('Avisos y diálogos',1500,920,'<div class="gm">'+''.join(f'<section><header><h3 class="nn-h3">{m["uso"]}</h3><button class="nn-b" data-o="{i}" aria-label="Abrir: {m["uso"]}">Abrir</button></header>{msj(m)}</section>' for i,m in enumerate(MJ))+'</div>'+''.join(msj(m,i) for i,m in enumerate(MJ))+'''<script>
let reloj;document.addEventListener('click',e=>{const o=e.target.closest('[data-o]');if(e.target.closest('dialog [data-x]'))e.target.closest('dialog').close();if(!o)return;const d=document.getElementById('m'+o.dataset.o),c=d.querySelector('[data-seg]');d.showModal();clearInterval(reloj);if(c){let s=60;c.textContent='1:00';reloj=setInterval(()=>{if(!d.open||--s<0)return clearInterval(reloj);c.textContent='0:'+String(s).padStart(2,'0')},1000)}});
</script>''','.gm{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,380px),400px));gap:36px 40px;justify-content:center}.gm header{display:flex;justify-content:space-between;align-items:center;margin-bottom:12px}.gm .nn-mensaje{box-shadow:var(--nn-shadow-tarjeta)}@media(max-width:600px){body{padding:16px!important}}'))
W('components/DialogoMensaje/README.md','''# DialogoMensaje

`nn-mensaje`: un mensaje que interrumpe. Aprobado el 2 de enero de 2027. Medidas y estructura: ver «Diálogos de mensaje» en la sección Estética.

| Uso | Cuándo |
|---|---|
| Éxito | El resultado trae un siguiente paso, como «Ver informe» |
| Confirmación | La acción firma o cambia el trabajo de otra persona |
| Advertencia | Se puede seguir, pero falta algo |
| Error | La acción falló. Dice qué quedó a salvo y ofrece «Reintentar» |
| Acción irreversible | No hay forma de regresar |
| Información | Algo impide trabajar como siempre |
| Sesión por cerrarse | Falta un minuto; lleva cuenta regresiva |

- **No se usa** para un resultado común («Cambios guardados»: va en el aviso de `Ventanas`), para errores de un campo (van junto al campo) ni para capturar datos (va una ventana).
- El título dice qué pasó o qué se pregunta. El texto, la consecuencia, en una o dos frases.
- Los botones dicen la acción: «Reintentar», no «Aceptar». Siempre son dos, y uno es la salida.
- Botón rojo solo en lo irreversible. Ahí «No se puede deshacer» va primero y el foco empieza en la salida.
- Esc equivale a la salida segura, nunca a cerrar sesión ni a continuar con datos incompletos.
- Nunca se abre sobre otra ventana: esa se cierra primero.
- Falta probarlo con lector de pantalla. Folios, correos y personas son inventados.
''')
EV=open('../evaluacion-r01/evaluacion.html').read()
W('components/EvaluacionNorma/preview.html','<!-- @dsCard group="Avisos y diálogos" height=820 width=1200 -->\n'+EV.replace('</style>','main{padding:24px 16px;gap:28px}main>header h1,main>header p,#s-regla{display:none}</style>',1))
W('components/EvaluacionNorma/README.md','''# EvaluacionNorma

Ventana que compara cada resultado de una muestra con los límites de su norma. Aprobado el 31 de diciembre de 2026.

1. **Lee:** la marca recorre la escala mientras llegan los datos.
2. **Evalúa:** un parámetro a la vez; la marca se detiene en el valor y la fila dice el resultado.
3. **Concluye:** «Cumple con la norma», «No cumple con la norma» o «Evaluación incompleta».

- Igual al mínimo o al máximo: cumple (confirmado por el laboratorio el 2026-12-31). Un parámetro puede tener solo mínimo o solo máximo.
- Sin valor nunca cuenta como «cumple»: la fila dice «Falta».
- ND (no detectado) cumple si solo hay máximo. Supone que el límite de detección es menor que ese máximo.
- El resultado se calcula con los datos; la animación solo lo muestra. No se guarda ni se decide nada en la animación.
- De 0.2 a 0.95 s por parámetro, con cerca de 5 s en total. «Ver resultado» la salta. Con movimiento reducido aparece directo.
- Color, ícono y texto dicen lo mismo. El lector de pantalla anuncia el inicio y la conclusión, no cada fila.
- Sin conexión: «No se pudo evaluar» y «Reintentar».
- El consumidor provee: folio, norma y, por parámetro, nombre, unidad, valor o ND, mínimo y máximo.
''')
BI=open('../bitacora-r03/bitacora.html').read()
W('components/Bitacora/preview.html','<!-- @dsCard group="Datos" height=1040 width=980 -->\n'+BI.replace('</style>','main{padding:20px 16px 40px}main>h1{display:none}</style>',1))
W('components/Bitacora/README.md','''# Bitacora

Formulario de una bitácora de análisis, en página o en ventana. Aprobado el 31 de diciembre de 2026.

| Momento | Se ve | Acciones |
|---|---|---|
| Captura | Campos | Guardar borrador, Terminar captura |
| Por revisar | Solo lectura | Dar visto bueno; Regresar al analista, con lo que debe corregir |
| Regresada | Campos y, arriba, quién la regresó y por qué | Las de captura |
| Con visto bueno | Solo lectura | Reabrir bitácora, con motivo |

- Bloqueada se lee como documento: sin cajas ni candados.
- Header: ensayo y folio de la muestra. La hoja abre con quién capturó y quién dio el visto bueno, y cierra con código, revisión y vigencia.
- Alcohol: repetibilidad = lectura mayor menos menor. La caja blanca es la tolerancia; cada línea, una lectura.
- Metanol y otros: repetibilidad = diferencia entre las dos mediciones, dividida entre su promedio, en %. El máximo se elige solo, según el parámetro y su promedio.
- Igual al máximo cumple.
- Fondo azul claro: dato que no se escribe porque viene de otra bitácora o se calcula.
- Fuera de criterio no se puede terminar la captura (supuesto). Sí se guarda como borrador.
- Enter pasa al siguiente campo. Acepta coma o punto decimal.
- El promedio aparece hasta tener todas las lecturas.
- Cerrar con cambios pregunta en el pie, sin otra ventana encima.
- Columnas, corridas, decimales y criterios son datos de cada bitácora.
''')
subprocess.run([sys.executable,'../modulo-bitacoras-r02/gen.py',LU],check=True)
MB=open('../modulo-bitacoras-r02/modulo.html').read()
W('components/ModuloBitacoras/preview.html','<!-- @dsCard group="Datos" height=1260 width=1360 -->\n'+MB)
W('components/ModuloBitacoras/README.md','''# ModuloBitacoras

Pantalla de bitácoras de una división: buscar un folio, ver qué falta y abrir cada bitácora. Aprobado el 31 de diciembre de 2026.

- Vive dentro de AppShell, en Bebidas alcohólicas > Bitácoras. Usa su HeaderPagina: placa con el ícono de la bitácora, título, código y revisión. «Actualizar» va en el header.
- **Folios de hoy** en dos grupos: pendientes y completas. Cada rayita es una bitácora; llena, aprobada.
- **Un renglón por bitácora**, no por parámetro: una bitácora con cuatro parámetros lleva un solo botón.
- El botón dice lo que toca: Capturar, Continuar, Corregir, Revisar o Ver. Solo «Ver» va sin relleno.
- Estados: Sin capturar, En captura, Regresada, Por revisar, Aprobada.
- Sin resultado se dice con palabras; `---` queda reservado para «no se solicitó».
- «Folio NisaNabani» y «Folio de ingreso» son distintos y siempre llevan su nombre.
- Al cerrar la bitácora, el foco vuelve a su botón y el avance se actualiza.
''')
import base64
mi=lambda k,n:f'<img src="data:image/svg+xml;base64,{base64.b64encode(open(f"../membresias-r01/svg/{k}.svg","rb").read()).decode()}" width="{n}" height="{n}" alt="">'
W('components/InsigniaMembresia/preview.html',pre('Datos',236,1000,'<ul class="fm">'+''.join(f'<li>{mi(k,96)}<b>{t}</b></li>' for k,t in(('hierro-1','Hierro 1'),('cobre-6','Cobre 6'),('bronce-11','Bronce 11'),('plata-16','Plata 16'),('oro-21','Oro 21'),('platino-26','Platino 26'),('diamante','Diamante')))+'</ul><p class="ch">'+''.join(f'<span>{mi(k+"-chico",28)}{t}</span>' for k,t in(('hierro-3','Hierro 3'),('plata-17','Plata 17'),('oro-24','Oro 24')))+'</p>','.fm{display:flex;flex-wrap:wrap;gap:16px 30px}.fm li{display:grid;justify-items:center;gap:6px}.fm b,.ch{color:var(--az);font-weight:600}.ch{display:flex;flex-wrap:wrap;gap:10px 26px;margin:22px 0 0}.ch span{display:flex;gap:8px;align-items:center}'))
W('components/InsigniaMembresia/README.md',"""# InsigniaMembresia

Nivel de membresía de un cliente. Aprobado el 31 de diciembre de 2026. Solo para bebidas alcohólicas.

- **Hexágono:** membresía. **Metal:** familia. **Agave:** suma pencas con cada familia. **Número:** nivel.
- 30 niveles en siete familias; Diamante lleva una gema en lugar de número.
- «Sin membresía» va solo en texto.
- Desde 48 px con agave; de 20 a 47 px, solo el número.
- Siempre con el nombre al lado: sin color, varias familias se parecen.
- No se muestra en aguas, alimentos ni suelos.
""")
W('components/Cover/preview.html','<!-- @dsCard height=288 -->\n'+pre('',0,0,'<div class="cv"><div><h1>Nisa Nabani</h1><p>Sistema de diseño y app shell del laboratorio</p></div><div class="ci">'+''.join(I(k,84) for k in('m-aguas-alimentos','s-recepcion-muestras','s-bitacora-suelos','s-ficha-aguas','m-calidad','r-destilacion'))+'</div></div>','html,body{height:100%}.cv{min-height:288px;display:flex;align-items:center;justify-content:space-between;gap:32px;flex-wrap:wrap;padding:32px 48px;color:#fff;background:linear-gradient(100deg,var(--n1),var(--n2))}.cv h1{font:600 44px/52px Poppins,sans-serif}.cv p{color:#DCE5FA;font-size:18px;line-height:26px;margin-top:6px}.ci{display:grid;grid-template-columns:repeat(3,84px);gap:14px;background:#fff;padding:18px;border-radius:24px}@media(max-width:700px){.ci{grid-template-columns:repeat(6,1fr);gap:8px;padding:12px}.ci img{width:36px;height:36px}.cv{padding:24px}.cv h1{font-size:32px;line-height:40px}}',0).split('\n',1)[1])
shutil.copy('README.src.md',P+'/README.md');shutil.copy('../entrega/implementacion.md',P+'/implementacion.md');shutil.copy('valores.src.md',P+'/valores.md')
# ---------- íconos como recursos
G={'Modulos':[(f'{m["c"][2:]}.svg',f'../modulos-r01/svg/{m["c"][2:]}.svg') for m in M],'Secciones':[(f'{k[2:]}.svg',f'../secciones-r01/svg/{k[2:]}.svg') for k in C if k[0]=='s'],'Registros':[(f'{k[2:]}.svg',f'../registros-r01/svg/{k[2:]}.svg') for k in C if k[0]=='r'],'Areas':[(f,f'../areas-final/svg/{f}') for f in('bebidas.svg','aguas.svg','alimentos.svg','suelos.svg')]}
json.dump([[g,n,os.path.abspath(f)] for g,l in G.items() for n,f in l],open('assets-subir.json','w'),ensure_ascii=False)
ij={'modulos':{m['id']:{'nombre':m['n'],'menu':m['l'],'color':f'Modulos/{m["c"][2:]}.svg'} for m in M},'secciones':{s['id']:{'nombre':s['n'],'menu':s['l'],'color':f'Secciones/{s["l"]}.svg'} for m in M for s in m['s']}}
W('assets/Modulos/iconos.json',json.dumps(ij,ensure_ascii=False,indent=1))
for g,t in {'Modulos':'Carpetas: los 11 módulos del menú. `iconos.json` asigna ícono por número de módulo y de sección.','Secciones':'Separadores: 45 dibujos para 51 secciones. Las secciones equivalentes comparten dibujo.','Registros':'Hojas: los seis registros de laboratorio.','Areas':'Cuadros a color de cuatro divisiones, para la pantalla Principal.'}.items(): W(f'assets/{g}/README.md',t+'\n')
print('íconos',sum(map(len,G.values())),'componentes',len(os.listdir(P+'/components')),'línea',len(ln))

# ---------- índice: los ids de las subidas se reconocen por el sha256 del archivo (subidas.json: sha256 → id)
if len(sys.argv)>2:
    import hashlib,datetime
    if os.path.exists('subidas.json'): U=json.load(open('subidas.json'))
    else: U={}
    t=open(sys.argv[2]).read().replace('\\','')
    U.update({b:a for a,b in re.findall(r'"opaque_id":"([0-9a-f]{32})"[^{}]*?"source_sha256":"([0-9a-f]{64})"',t)});H={hashlib.sha256(open(f,'rb').read()).hexdigest() for l in G.values() for _,f in l};json.dump({k:v for k,v in U.items() if k in H},open('subidas.json','w'),indent=0)
    now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    NG={'Modulos':'Módulos','Areas':'Áreas'};AG={}
    for g,l in G.items():
        AG[g]={'name':NG.get(g,g),'tile':'s','order':[n for n,_ in l],'files':{}}
        for n,f in l:
            b=open(f,'rb').read();AG[g]['files'][n]={'name':n,'blob':U[hashlib.sha256(b).hexdigest()],'size':len(b),'type':'image/svg+xml'}
    W('design-system.json',json.dumps({'v':3,'layout':'files','createdOnFiles':{'v':1,'at':'2026-12-31T22:06:23Z'},'title':'Nisa Nabani','namespace':'NisaNabani','libraries':[],'sections':{},'groups':list(G),'assetGroups':AG,'blobs':{},'docs':{'sections':[]},'lastChange':{'by':'Claude','at':now,'via':'Claude Code','note':'Sistema de diseño y app shell'}},ensure_ascii=False,indent=1))
    print('índice con',sum(len(a['files']) for a in AG.values()),'íconos')
