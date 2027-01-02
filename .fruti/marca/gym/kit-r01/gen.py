# Kit de Serie: íconos, cuerpo e ilustraciones. python3 gen.py → iconos/ cuerpo/ ilustraciones/ sprite.svg kit.html
import os,re,json
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for d in('iconos','cuerpo','ilustraciones'):os.makedirs(d,exist_ok=True)
V,G,H='#D4FF1A','#15181A','#F3F6EE';N1,N2,N3,N4='#374140','#4F5B58','#77838A','#62706C'
c=lambda x,y,r:f'M{x-r} {y}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0z'
# ÍCONOS: retícula 24, trazo 2.25, cortes rectos, todo inclinado 7° como la marca
IC={'Secciones':{'rutinas':('Rutinas','M7 5v14M3 8.5v7M17 5v14M21 8.5v7M7 12h10'),'progreso':('Progreso','M2.5 18.500l6.500-7 4 3.500 7.500-8.500M14.500 5.500h6.500v6.500')},
'Acciones':{'agregar':('Agregar','M12 4v16M4 12h16'),'restar':('Restar','M4 12h16'),'listo':('Listo','M3.5 12.500l5.500 5.500L20.500 6'),'cerrar':('Cerrar','M5 5l14 14M19 5L5 19'),'atras':('Atrás','M15.500 4l-8 8 8 8'),'mover-arriba':('Mover arriba','M4 16l8-8 8 8'),'mover-abajo':('Mover abajo','M4 8l8 8 8-8'),'ordenar':('Ordenar','M7 20V5M2.500 9.500L7 5l4.500 4.500M17 4v15M12.500 14.500L17 19l4.500-4.500'),'deshacer':('Deshacer','M9 3.500L4 8.500l5 5M4 8.500h10a5.700 5.700 0 0 1 0 11.400H7'),'buscar':('Buscar',c(10.5,10.5,6.5)+'M15.200 15.200L21 21'),'editar':('Editar','M4 20l1-5L16.500 3.500l4 4L9 19zM13.300 6.700l4 4'),'eliminar':('Eliminar','M3 6.500h18M9 6.500v-3h6v3M5.500 6.500l1 14h11l1-14M10 10.500v6M14 10.500v6'),'guardar-copia':('Descargar copia','M12 3v11.500M6.500 9.500L12 15l5.500-5.500M4 16.500v4h16v-4')},
'Entrenamiento':{'series':('Series','M6 4v16M12 4v16M18 4v16'),'repeticiones':('Repeticiones','M4 11V6h15M15.500 2L19.500 6l-4 4M20 13v5H5M8.500 22l-4-4 4-4'),'kilos':('Kilos',c(12,5.7,2.7)+'M6.500 9.500h11l3 11h-17z'),'maximo':('Máximo','M4 3.500h16M12 21V8.500M6 14l6-6 6 6'),'minutos':('Minutos',c(12,13.7,7.3)+'M12 14V9.500M9 2.500h6'),'calendario':('Días','M3.500 5.500h17v15h-17zM3.500 10.500h17M8 2.500v5M16 2.500v5'),'descanso':('Descanso','M20 14.500A8.500 8.500 0 1 1 9.500 4a7 7 0 0 0 10.500 10.500z')},
'Cardio':{'caminadora':('Caminadora',c(8.5,4.2,1.5)+'M8.500 7.500v5.500l-3.500 4M8.500 12.500l4 4M2.500 20h16.500L21 7h-4'),'bicicleta':('Bicicleta',c(5.7,16.5,3.7)+c(18.3,16.5,3.7)+'M5.700 16.500L9.500 9h6l2.800 7.500M9.500 9l3 7.500M7 8.500h4.500M15.500 9l-1-4h3.500'),'eliptica':('Elíptica',c(17,14.5,4)+'M2.500 17.500l14.500-3M8.500 16L11 3.500h4M2.500 21.200h19'),'escaladora':('Escaladora','M2.500 20.500H7.500V16H12v-4.500h4.500V7h5M3.500 11.500l6-6M4.500 5h5.500v5.500')},
'Medidas':{'peso':('Peso','M3.500 3.500h17v17h-17zM7 11.500a5.300 5.300 0 0 1 10 0zM12 11.500l1.800-3'),'grasa':('Grasa corporal',c(7,7,3)+c(17,17,3)+'M19 4.500L5 19.500'),'cinta':('Cinta métrica','M3 4h9.500a5 5 0 0 1 5 5v8h-14.500z'+c(10.2,10.5,2.4)+'M17.500 17h4.500v4.500'),'plicometro':('Plicómetro','M12 1.500v4M12 5C4 6 2.500 15 9.800 20.500M12 5c8 1 9.500 10 2.200 15.500M6.500 17.500l3.800-1.500M17.500 17.500l-3.800-1.500'),'especialista':('Especialista',c(9,7,3.6)+'M2.500 20.500v-5.500h9M13 17.500l3 3 5.500-6')}}
M=re.search(r'viewBox="([^"]+)".*? d="([^"]+)"',open('../final/svg/simbolo-chico.svg').read());bx,by,bw,bh=map(float,M[1].split());k=20.5/bw
HOY=f'<path fill="currentColor" stroke="none" transform="translate({12-(bx+bw/2)*k:.3f} {12-(by+bh/2)*k:.3f}) scale({k:.4f})" d="{M[2]}"/>'
IN={'hoy':HOY};ET={'hoy':'Hoy'}
for g in IC.values():
    for i,(n,d) in g.items():IN[i]=f'<path transform="translate(1.473) skewX(-7)" d="{re.sub(r"(\.[0-9]*?)0+(?![0-9])",lambda m:m[1] if m[1]!="." else "",d)}"/>';ET[i]=n
AT='fill="none" stroke="currentColor" stroke-width="2.25" stroke-miterlimit="8"'
for i,x in IN.items():open(f'iconos/{i}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" {AT}>{x}</svg>')
open('sprite.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg">'+''.join(f'<symbol id="{i}" viewBox="0 0 24 24" {AT}>{x}</symbol>' for i,x in IN.items())+'</svg>')
# CUERPO: placas con huecos, como los cortes del símbolo. Solo la mitad; la otra es espejo
CU={'frente':[('','M62 37L66 35 80 42 62 42.500z'),('hombro','M84 43.500C94 43 100 51 99 64L88.500 60 82.500 47z'),('pecho','M61.300 45L80 45 86.500 60C84 70 72 73 61.300 68.500z'),('brazo','M88.500 63L99 67 100 87 91.500 87z'),('','M91.700 89.800L100.300 89.800 104.500 115 98 116z'),('','M98.300 118.600L104.800 117.800 105.500 128 100 130z'),('abdomen','M61.300 71.500L74 73 74 82 61.300 82zM61.300 84.500L74 84.500 74 94 61.300 94zM61.300 96.500L74 96.500 72.500 110 61.300 117zM76.500 73.500L85 69 82.500 88 84.500 106 76 108.500z'),('pierna','M74.500 112.500L85.500 108.800C92 126 91 150 85.500 167L78 167zM61.800 120.500L72 114.500 75.400 163 67 163zM69 182L84 182C88 196 84 210 82 222L75 222z'),('','M68 170L85 170 84 179 69.500 179zM74 225L82 225 86 234 74 234z')],
'espalda':[('espalda','M61.300 33.500L66 35 81 42 70.500 57 61.300 74zM82.300 46.500L87 62 84.500 84 71 99.500 61.300 103.500 61.300 79 72.800 58.500zM61.300 106.500L72 102 83 90 84.500 105.500 61.300 113.500z'),('hombro','M84 43.500C94 43 100 51 99 64L88.500 60 82.500 47z'),('brazo','M88.500 63L99 67 100 87 91.500 87z'),('','M91.700 89.800L100.300 89.800 104.500 115 98 116z'),('','M98.300 118.600L104.800 117.800 105.500 128 100 130z'),('pierna','M61.300 116.500L85 108.500C92 120 89 134 80 139.500L61.300 136.500zM77 143.500L88.500 137.500C90 152 87 160 85 169L77 169zM62.500 139.700L74.500 142.500 74.500 169 67 169zM68 173L75 172 75 205 72.500 205C67 196 66 184 68 173zM77.500 172L84.500 173C88.500 184 87 196 81.500 205L77.500 205z'),('','M73 208L81.500 208 81 223 74 223zM74 226L81.500 226 83 234 74 234z')]}
def cuerpo(v,on,cl=False):
    o=f'<ellipse cx="60" cy="17" rx="10" ry="13" fill="{N4}"/>'
    for g,d in CU[v]:
        f=f'class="m" data-m="{g}"' if cl and g else f'fill="{V if g in on else N4}"'
        o+=f'<path {f} d="{d}"/><path {f} transform="matrix(-1 0 0 1 120 0)" d="{d}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="10 0 100 238"><g transform="translate(14.600) skewX(-7)">{o}</g></svg>'.replace('14.600','14.6')
RU={'pierna':('Pierna',['pierna'],['pierna']),'espalda-hombro-biceps':('Espalda, hombro posterior y bíceps',['brazo'],['espalda','hombro']),'pecho-triceps-hombro':('Pecho, tríceps y hombro',['pecho','hombro'],['brazo'])}
def par(a,b):
    f=lambda v,o,x:cuerpo(v,o).replace('<svg xmlns="http://www.w3.org/2000/svg" viewBox="10 0 100 238">',f'<g transform="translate({x})">').replace('</svg>','</g>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="10 0 206 238">{f("frente",a,0)}{f("espalda",b,106)}</svg>'
for i,(n,a,b) in RU.items():open(f'cuerpo/{i}.svg','w').write(par(a,b))
# ILUSTRACIONES: 320×220, piso en 186
R=lambda x,y,w,h,f,r=0:f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}"'+(f' rx="{r}"' if r else '')+'/>'
F=lambda x,y,w,h,r=3:f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="none" stroke="{N3}" stroke-width="2.5" stroke-dasharray="7 6"/>'
D=lambda x,h,f,cy=118,w=17,b=0:R(x,cy-h/2,w,h,f,3) if not b else R(x,cy-h/2,w,h/2-b,f,3)+R(x,cy+b,w,h/2-b,f,3)
piso=lambda a=16,b=304:R(a,188,b-a,5,N2)
IL={
'sin-rutinas':('Sin rutinas','Barra sin discos. Falta poner el primero.',piso()+''.join(R(x,56,12,130,N1)+R(x-16,178,44,8,N1,2)+R(x-3,86,18,7,N2) for x in(82,226))+R(8,75,304,8,H,2)+F(16,42,15,74)+F(36,42,15,74)+F(269,42,15,74)+F(289,42,15,74)+f'<path fill-rule="evenodd" fill="{V}" d="{c(160,150,36)+c(160,150,8)}"/><path fill="none" stroke="{G}" stroke-width="3" d="{c(160,150,25)}"/>'),
'terminado':('Entreno terminado','Barra completa: los discos son tus rayas.',piso()+''.join(D(x,hh,V,118,17,9) for x,hh in((28,84),(50,110),(72,136),(231,136),(253,110),(275,84)))+R(8,114,304,8,H,2)+R(94,110,7,16,H,2)+R(219,110,7,16,H,2)),
'nuevo-maximo':('Nuevo máximo','Entra un disco más que la vez pasada.',piso()+''.join(D(x,136,f,118,20,9) for x,f in((64,N1),(90,N2),(116,N3)))+R(0,114,190,8,H,2)+R(50,108,9,20,H,2)+D(214,136,V,118,20)+R(244,84,46,6,V)+R(244,115,66,6,V)+R(244,146,34,6,V)),
'descanso':('Día de descanso','Banca, toalla y agua. Nada que cargar.',piso()+R(74,128,11,58,N1)+R(206,128,11,58,N1)+R(52,110,186,18,N2,4)+R(140,104,48,56,H,2)+R(140,140,48,7,V)+R(96,168,48,6,N3)+R(92,158,9,26,N3,2)+R(103,154,9,34,N3,2)+R(128,154,9,34,N3,2)+R(139,158,9,26,N3,2)+R(258,132,28,54,V,5)+R(263,118,18,10,V,2)+R(266,104,12,11,H,2)+R(258,150,28,5,G)),
'sin-peso':('Sin peso anotado','Báscula en espera de tu primer dato.',R(74,26,172,166,N1,18)+R(120,42,80,34,G,5)+R(136,56,20,5,V)+R(164,56,20,5,V)+''.join(f'<g transform="translate({x}) scale({s} 1)"><path fill="{N3}" d="M-18 112C-20 96 12 94 12 114C12 130 6 138 6 152C6 172-14 172-14 152C-14 138-16 126-18 112z"/>'+''.join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="{N3}"/>' for a,b,r in((10,94,5),(1,89,3.8),(-7,90,3.3),(-14,94,2.9),(-19,100,2.5)))+'</g>' for x,s in((126,1),(194,-1)))),
'sin-progreso':('Sin progreso todavía','La primera sesión ya cuenta. Las demás la superan.',piso()+R(44,138,32,48,V,3)+''.join(F(x,186-hh,32,hh-2) for x,hh in((94,70),(144,94),(194,118),(244,144))))}
ilu=lambda x:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 220"><g transform="translate(13.5) skewX(-7)">{x}</g></svg>'
for i,(n,_,x) in IL.items():open(f'ilustraciones/{i}.svg','w').write(ilu(x))
# PÁGINA
ico=lambda i,z=24:f'<svg width="{z}" height="{z}" viewBox="0 0 24 24" {AT} aria-hidden="true">{IN[i]}</svg>'
S={'Secciones':{'hoy':0,**IC['Secciones']},**{a:b for a,b in IC.items() if a!='Secciones'}}
oc=lambda s:s.replace('<svg ','<svg aria-hidden="true" ',1)
T=open('plantilla.html').read()
for a,b in{'iconos':''.join(f'<section class="g"><h3>{g}</h3><ul>{"".join(f"<li>{ico(i)}<span>{ET[i]}</span></li>" for i in l)}</ul></section>' for g,l in S.items()),
'total':str(len(IN)),'frente':oc(cuerpo('frente',[],1)),'espalda':oc(cuerpo('espalda',[],1)),
'rutinas':''.join(f'<li>{oc(par(a,b))}<div><b>{n}</b></div></li>' for n,a,b in RU.values()),
'ilus':''.join(f'<figure>{oc(ilu(x))}<figcaption><b>{n}</b>{t}</figcaption></figure>' for n,t,x in IL.values())}.items():T=T.replace('{{'+a+'}}',b)
T=re.sub(r'\{\{i:([\w-]+)(?::(\d+))?\}\}',lambda m:ico(m[1],m[2] or 24),T);T=re.sub(r'\{\{l:([\w-]+)\}\}',lambda m:oc(ilu(IL[m[1]][2])),T)
open('kit.html','w').write(T);print(len(IN),'íconos',os.path.getsize('sprite.svg'),'bytes')
