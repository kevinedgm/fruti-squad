# python3 build.py → dist/, la carpeta que se publica. Necesita node con playwright para los PNG
import os,json,runpy,hashlib,subprocess,shutil
A=os.path.dirname(os.path.abspath(__file__));K=runpy.run_path(A+'/../kit-r01/gen.py');os.chdir(A);os.makedirs('dist',exist_ok=True)
L=lambda n:open(f'../final/svg/{n}.svg').read();R=lambda n:open('src/'+n).read()
FU='https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@1,800&family=Barlow:wght@400;500;600&display=swap'
sin=lambda s:s.split(' role="img"')[0]+s[s.index('>'):]
k={'iconos':K['IN'],'ilus':{i:v[2] for i,v in K['IL'].items()},'cuerpo':K['CU'],'cuentas':[sin(L(f'cuenta-{i}')) for i in range(1,6)],'simbolo':sin(L('simbolo')).replace('<svg','<svg aria-hidden="true"')}
J=R('app.js');i=J.index('function abreLocal');JS=J[:i]+R('nube.js')+J[i:]
h=f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>Serie</title><meta name="description" content="Tus entrenos, tu peso y tu progreso."><meta name="robots" content="noindex"><meta name="theme-color" content="#15181A"><link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icono-192.png"><link rel="apple-touch-icon" href="icono-180.png"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Serie"><meta name="apple-mobile-web-app-status-bar-style" content="black"><link rel="stylesheet" crossorigin href="{FU.replace('&','&amp;')}"><style>{R('app.css')}</style></head><body><div class="ap" id="ap"></div><div id="av" role="status"></div><dialog id="sh" aria-labelledby="st"></dialog><noscript>Serie necesita JavaScript para funcionar.</noscript><script>const K={json.dumps(k,ensure_ascii=False,separators=(',',':'))};
const NUBE=false;
{JS}</script></body></html>'''
open('dist/index.html','w').write(h)
# Versión para Claude: una sola página, sin archivos de instalación, con los datos en la cuenta
import re
c=re.sub(r'<link rel="(manifest|icon|apple-touch-icon)"[^>]*>|<meta name="(apple|mobile)-[^>]*>|<meta name="(robots|description)"[^>]*>','',h).replace('<!doctype','<!DOCTYPE').replace('const NUBE=false','const NUBE=true').replace('<title>Serie</title>','<title>Serie</title><meta name="claude:search" content="Serie es una app de gimnasio para el celular: registro de entrenos, gym tracker, workout log. Se arman rutinas por día, se anotan kilos y repeticiones de cada serie, cardio, peso corporal y porcentaje de grasa, y se ve el progreso en gráficas. Fondo grafito con amarillo neón, letras inclinadas y figuras del cuerpo que marcan los músculos trabajados.">')
os.makedirs('claude',exist_ok=True);open('claude/index.html','w').write(c)
open('dist/sw.js','w').write(R('sw.js').replace('{{version}}',hashlib.sha256((h+R('sw.js')).encode()).hexdigest()[:10]).replace('{{fuentes}}',FU))
ic=lambda n,t,p:{'src':n,'sizes':t,'type':'image/png','purpose':p}
json.dump({'id':'./','name':'Serie','short_name':'Serie','description':'Tus entrenos, tu peso y tu progreso.','lang':'es-MX','start_url':'./','scope':'./','display':'standalone','orientation':'portrait','background_color':'#15181A','theme_color':'#15181A','icons':[ic('icono-192.png','192x192','any'),ic('icono-512.png','512x512','any'),ic('icono-mask.png','512x512','maskable')]},open('dist/manifest.webmanifest','w'),ensure_ascii=False,indent=1)
subprocess.run(['node','-e','''const{chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch();for(const[s,o,z]of[['icono','icono-192',192],['icono','icono-512',512],['icono-maskable','icono-mask',512],['icono-apple','icono-180',180]]){const p=await b.newPage({viewport:{width:z,height:z}});await p.setContent('<style>body{margin:0}svg{display:block;width:100vw;height:100vh}</style>'+fs.readFileSync('../final/svg/'+s+'.svg','utf8'));await p.screenshot({path:'dist/'+o+'.png',omitBackground:true})}await b.close()})()'''],check=True)
print({x:os.path.getsize('dist/'+x)//1024 for x in sorted(os.listdir('dist'))},'KB')
