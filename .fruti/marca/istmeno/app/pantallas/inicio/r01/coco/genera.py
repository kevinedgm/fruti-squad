# Arma inicio.html (enlaza estilos) y fuentes/inicio-istmeno.html (todo en un archivo, no versionado porque lleva la fuente).
import sys,os,base64,json; sys.dont_write_bytecode=True
A=os.path.dirname(os.path.abspath(__file__)); M=os.path.normpath(A+'/../../../../..'); C=M+'/app/componentes'; sys.path[:0]=[C+'/marca',C+'/armazon',C+'/iconos',C+'/dibujos']
from marca import JIC; from armazon import armazon,logo,cuenta; from iconos import icono; import dibujos
alerta='<svg class="i" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" aria-hidden="true"><circle cx="8" cy="8" r="6.5"/><path d="M8 4.8v3.8M8 11.2v.1"/></svg>'
flecha='<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>'
CONT=f'''<div class="zona"><header class="cabecera"><div class="cabecera__barra"><div class="cabecera__logo">{logo()}</div>{cuenta(texto=False)}</div>
<div class="cabecera__texto"><h1 tabindex="-1">Hoy</h1><p id="fecha"></p><p id="avance"></p></div>{JIC}</header>
<main id="contenido" tabindex="-1">
<div class="avisos" role="alert" hidden><div class="aviso" data-tono="aviso">{alerta}<div><b></b><span></span></div></div></div>
<section aria-labelledby="t1"><h2 id="t1">Qué toca hoy</h2><ul class="lamina" id="tareas"></ul><button type="button" class="enlace todas" hidden></button></section>
<section class="proceso" aria-labelledby="t2"><h2 id="t2">En proceso</h2><ol class="etapas"></ol></section>
<details class="lamina hechas"><summary><span id="cuantas"></span>{flecha}</summary><ul></ul></details>
</main><p class="nota" role="status"></p><p id="voz" role="status" style="position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);margin:0"></p></div>'''
def html(css,js): return f'''<!doctype html>
<html lang="es-MX"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><meta name="theme-color" content="#1B2026"><title>Hoy · ISTMEÑO</title>
{css}</head><body>
{armazon('inicio',CONT)}
<script type="application/json" id="iconos">{json.dumps({n:icono(n) for n in ('agave','horno','molino','tina','alambique','botella')})}</script>
<script type="application/json" id="dibujos">{json.dumps(dict(listo=dibujos.dia_cumplido(),vacio=dibujos.cuenco_vacio()))}</script>
{js}</body></html>'''
L=lambda f:open(f).read(); R=lambda f:os.path.relpath(f,A)
CSS=[M+'/final/istmeno-tokens.css']+[f'{C}/{x}.css' for x in ('base','armazon/armazon','pagina/pagina','cargador/cargador')]+[A+'/inicio.css']; JS=[C+'/cargador/cargador.js',C+'/pagina/pagina.js',A+'/inicio.js']
ff=lambda src:'<style>'+''.join(f"@font-face{{font-family:Archivo;font-weight:{w};src:url({src(w)});font-display:swap}}" for w in (400,600,700))+'</style>'
b=lambda w:'data:font/ttf;base64,'+base64.b64encode(open(f'{M}/fuentes/tipos/Archivo-{w}.ttf','rb').read()).decode()
open(A+'/inicio.html','w').write(html(ff(lambda w:R(f'{M}/fuentes/tipos/Archivo-{w}.ttf'))+''.join(f'<link rel="stylesheet" href="{R(c)}">' for c in CSS),''.join(f'<script src="{R(j)}"></script>' for j in JS)))
open(M+'/fuentes/inicio-istmeno.html','w').write(html(ff(b)+'<style>'+''.join(map(L,CSS))+'</style>','<script>'+'\n'.join(map(L,JS))+'</script>'))
