# Paquete para desarrollo. Uso: python3 gen.py <carpeta de salida> <LICENSE de lucide> → iconos-nisanabani/ y .zip
import os,sys,json,shutil,glob
D=os.path.dirname(os.path.abspath(__file__));out=os.path.join(sys.argv[1],'iconos-nisanabani');R=os.path.dirname(D)
if os.path.exists(out): shutil.rmtree(out)
os.makedirs(out);cp=shutil.copy
shutil.copytree(R+'/menu-r01/svg',out+'/menu/svg');cp(R+'/menu-r01/sprite.svg',out+'/menu/')
for n in('modulos-r01','secciones-r01','registros-r01','documentos-r05'): shutil.copytree(f'{R}/{n}/svg',f'{out}/{n[:-4]}')
for a,b in(('estatus-r01','estatus'),('membresias-r01','membresias')): shutil.copytree(f'{R}/{a}/svg',f'{out}/{b}')
os.makedirs(out+'/estetica')
for f in('ESTETICA.md','nisa.css','nisa.js','ejemplo.html','guia.html'): cp(f'{R}/estetica-r01/{f}',out+'/estetica/')
sys.path.insert(0,R+'/modulos-r01')
import importlib.util as iu;sp=iu.spec_from_file_location('m',R+'/modulos-r01/gen.py');m=iu.module_from_spec(sp);sp.loader.exec_module(m)
shutil.copytree(R+'/mensajes-r04/svg',out+'/estetica/senales')
M=json.load(open(R+'/menu-r01/menu.json'))['menu']
J={'modulos':{str(x['modulo']):{'nombre':x['nombre'],'menu':x['icono'],'color':f"modulos/{m.IDS[x['modulo']]}.svg"} for x in M},'secciones':{s['seccion']:{'nombre':s['nombre'],'menu':s['icono'],'color':f"secciones/{s['icono']}.svg"} for x in M for s in x['secciones']}}
json.dump(J,open(out+'/iconos.json','w'),ensure_ascii=False,indent=2)
sprite=open(out+'/menu/sprite.svg').read()
for g in J.values():
    for i,v in g.items(): assert os.path.exists(f"{out}/{v['color']}") and f'id="nn-{v["menu"]}"' in sprite and os.path.exists(f"{out}/menu/svg/{v['menu']}.svg"),i
assert (len(J['modulos']),len(J['secciones']))==(11,51)
for f in('INSTRUCCIONES.md','IconoMenu.vue'): cp(D+'/'+f,out)
cp(sys.argv[2],out+'/LICENCIA-LUCIDE.txt');shutil.make_archive(out,'zip',sys.argv[1],'iconos-nisanabani');print({k:len(glob.glob(f'{out}/{k}/**/*.svg',recursive=True)) for k in('menu','modulos','secciones','registros','documentos')})
# el mismo paquete en un solo archivo de texto, para el artifact del sistema de diseño
T={os.path.relpath(f,out):open(f,encoding='utf-8').read() for f in sorted(glob.glob(out+'/**/*',recursive=True)) if os.path.isfile(f) and not f.endswith('guia.html')}
os.makedirs(R+'/sistema/project/entrega',exist_ok=True);json.dump(T,open(R+'/sistema/project/entrega/paquete.json','w',encoding='utf-8'),ensure_ascii=False,indent=0);print('paquete',len(T),os.path.getsize(R+'/sistema/project/entrega/paquete.json'))
