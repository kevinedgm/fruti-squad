# Demo del Cargador: demo.html (enlaza) y fuentes/cargador-istmeno.html (un solo archivo).
import os,base64
A=os.path.dirname(os.path.abspath(__file__)); M=os.path.normpath(A+'/../../..'); L=lambda f:open(f).read()
import re
S=L(M+'/app/isotipo/i05/jicara-cargando.svg').strip().replace('\n','')
J=re.sub(r'const SIMBOLO=`[^`]*`',lambda m:'const SIMBOLO=`'+S+'`',L(A+'/cargador.js')); open(A+'/cargador.js','w').write(J)
CSS=[M+'/final/istmeno-tokens.css',A+'/../base.css',A+'/cargador.css']
LOC='''*{box-sizing:border-box}body{margin:0;background:var(--ist-s-fondo);color:var(--ist-t-texto);font:var(--ist-letra-texto)}main{max-width:480px;margin:auto;padding:var(--ist-esp-5)}h1{font:var(--ist-letra-titulo);margin:0 0 var(--ist-esp-2)}main>p{margin:0 0 var(--ist-esp-5);color:var(--ist-t-texto-2)}.lista{display:grid;gap:var(--ist-esp-3)}.caso{padding:var(--ist-esp-4);background:var(--ist-s-superficie);border:1px solid var(--ist-t-linea);border-radius:var(--ist-radio-control)}.caso p{margin:0 0 var(--ist-esp-3);color:var(--ist-t-texto-2);font:var(--ist-letra-chica)}'''
CASOS=[('normal','Guardar lote','Tarda 2 segundos y confirma.'),('rapido','Guardar rápido','Tarda 0.2 segundos: el overlay no aparece.'),('lento','Guardado lento','A los 8 segundos avisa y deja cancelar.'),('falla','Guardar sin señal','Falla, explica y deja reintentar.'),('abrir','Abrir la app','Fondo completo, después de entrar.')]
JS='''const $=s=>document.querySelector(s),voz=$('#nota');const C={
normal(){const c=Cargador.abrir({texto:'Guardando lote 24-034'});setTimeout(()=>c.listo('Lote guardado'),2000)},
rapido(){const c=Cargador.abrir({texto:'Guardando lote 24-034'});setTimeout(()=>{c.listo();voz.textContent='Guardado, sin overlay.'},200)},
lento(){let x=setTimeout(()=>c.listo('Lote guardado'),14000);const c=Cargador.abrir({texto:'Guardando lote 24-034',alCancelar(){clearTimeout(x);voz.textContent='Cancelado. No se guardó el lote.'}})},
falla(){const c=Cargador.abrir({texto:'Guardando lote 24-034'});setTimeout(()=>c.fallo({titulo:'No se guardó el lote',detalle:'No hay señal. Lo que escribiste sigue aquí.',alReintentar:C.normal}),1800)},
abrir(){const c=Cargador.abrir({texto:'Abriendo Producción',fondo:'opaco'});setTimeout(()=>c.cerrar(),3000)}};
document.querySelectorAll('[data-c]').forEach(b=>b.onclick=()=>{voz.textContent='';C[b.dataset.c]()});'''
def html(css,js): return f'''<!doctype html><html lang="es-MX"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><title>Cargador · ISTMEÑO</title>{css}<style>{LOC}</style></head><body><main><h1>Overlay de carga</h1><p>Toca cada caso para verlo. Datos ficticios.</p><div class="lista">{''.join(f'<div class="caso"><p>{d}</p><button type="button" class="boton" data-c="{k}">{t}</button></div>' for k,t,d in CASOS)}</div><p id="nota" role="status"></p></main>{js}</body></html>'''
ff=lambda src:'<style>'+''.join(f"@font-face{{font-family:Archivo;font-weight:{w};src:url({src(w)});font-display:swap}}" for w in (400,600,700))+'</style>'
b=lambda w:'data:font/ttf;base64,'+base64.b64encode(open(f'{M}/fuentes/tipos/Archivo-{w}.ttf','rb').read()).decode()
open(A+'/demo.html','w').write(html(ff(lambda w:f'../../../fuentes/tipos/Archivo-{w}.ttf')+''.join(f'<link rel="stylesheet" href="{os.path.relpath(c,A)}">' for c in CSS),f'<script src="cargador.js"></script><script>{JS}</script>'))
open(M+'/fuentes/cargador-istmeno.html','w').write(html(ff(b)+'<style>'+''.join(map(L,CSS))+'</style>',f"<script>{L(A+'/cargador.js')}{JS}</script>"))
