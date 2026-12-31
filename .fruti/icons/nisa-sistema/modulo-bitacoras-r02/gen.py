# Módulo de bitácoras dentro del app shell · Nisa Nabani · r02. Uso: python3 gen.py <icons de lucide-static> → modulo.html
# Shell: ../shell-header-r02/header.html. Formularios: ../bitacora-r03. Los estilos del módulo quedan dentro de .mod.
import os,re,sys,importlib.util as iu
D=os.path.dirname(os.path.abspath(__file__));LU=os.path.abspath(sys.argv[1]);r=lambda f:open(f'{D}/{f}').read()
sp=iu.spec_from_file_location('bi',D+'/../bitacora-r03/gen.py');bi=iu.module_from_spec(sp);sp.loader.exec_module(bi)
s=r('../shell-header-r02/header.html')
def c(a,b):
    global s;assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
css=bi.arma('/*FORM-CSS*/')+r('modulo.css')
KF=r'@keyframes [\w-]+\{(?:[^{}]*\{[^{}]*\})+\}';kf=''.join(re.findall(KF,css))+'@keyframes br{from{background-position:100% 0}to{background-position:0 0}}';css=re.sub(KF,'',css)
c('</style></head>','.mod{'+bi.arma('/*TOKENS*/')+'--sale:cubic-bezier(.2,.8,.2,1);--mono:"Google Sans Code",ui-monospace,monospace;'+css+'}'+kf+'</style></head>')
c('<script>const L=','<div class="mod" id="mod">'+r('modulo.parte.html')+"</div><script>const MOD=document.getElementById('mod');MOD.remove();const L=")
ic=''.join(re.findall(r'<(?:path|circle|rect|line)[^>]*>',re.sub(r'\s+',' ',open(LU+'/refresh-cw.svg').read())))
sec='3-11' # Bebidas alcohólicas > Bitácoras
c("const X={",f"L.refresh='{ic}';const X={{'{sec}':{{n:'Bitácoras de bebidas alcohólicas',i:I('s-bitacora-bebidas'),d:'BIT-06-01, Revisión 00, 8 ene 2023',b:['refresh','Actualizar']}},")
c("let H=location.hash.slice(2);",f"if(!location.hash)try{{history.replaceState(null,'','#/s/{sec}')}}catch(_){{}}let H=location.hash.slice(2)||'s/{sec}';")
c("$('abre').onclick=$('abre2')",f"if(p.s&&p.s.id=='{sec}'&&p.t=='s')$('con').replaceChildren(MOD);$('abre').onclick=$('abre2')")
js=bi.arma('/*FORM-JS*/').replace('e=document)','e=RAIZ)')+r('modulo.js')
c('</script></body>','</script><script>{const RAIZ=MOD;'+js+'}</script></body>')
open(D+'/modulo.html','w').write(s)
