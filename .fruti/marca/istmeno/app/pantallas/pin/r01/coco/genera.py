# Arma pin.html (enlaza estilos) y fuentes/pin-istmeno.html (todo en un archivo, no versionado porque lleva la fuente).
import sys,os,base64; sys.dont_write_bytecode=True
A=os.path.dirname(os.path.abspath(__file__)); M=os.path.normpath(A+'/../../../../..'); sys.path.insert(0,M+'/app/componentes/marca')
from marca import CABECERA
alerta='<svg class="i" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" aria-hidden="true"><circle cx="8" cy="8" r="6.5"/><path d="M8 4.8v3.8M8 11.2v.1"/></svg>'
borra='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8.6 5.5H19a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H8.6a2 2 0 0 1-1.5-.7L2.5 12l4.6-5.8a2 2 0 0 1 1.5-.7ZM11.5 9.5l5 5M16.5 9.5l-5 5"/></svg>'
teclas=''.join(f'<button type="button" class="tecla" data-n="{n}">{n}</button>' for n in '1234567890')+f'<button type="button" class="tecla borrar" aria-label="Borrar último número">{borra}</button>'
def html(css,js): return f'''<!doctype html>
<html lang="es-MX"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><meta name="theme-color" content="#1B2026"><title>PIN · ISTMEÑO</title>
{css}</head><body>
<div class="pantalla pin" data-estado="reposo">
{CABECERA}
<main class="panel"><div class="forma">
<div><h1 tabindex="-1">Hola</h1><p class="mensaje" role="alert">{alerta}<span></span></p></div>
<div class="casillas" aria-hidden="true">{'<i></i>'*4}</div>
<div class="teclas" role="group" aria-label="Teclado del PIN">{teclas}</div>
<button type="button" class="boton" id="usar" hidden>Usar mi contraseña</button>
<div class="salidas"></div>
<p id="voz" role="status" style="position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);margin:0"></p>
</div></main></div>
{js}</body></html>'''
L=lambda f:open(f).read(); R=lambda f:os.path.relpath(f,A)
CSS=[M+'/final/istmeno-tokens.css']+[f'{M}/app/componentes/{x}.css' for x in ('base','marca/marca','cargador/cargador')]+[A+'/pin.css']; JS=[M+'/app/componentes/cargador/cargador.js',A+'/pin.js']
ff=lambda src:'<style>'+''.join(f"@font-face{{font-family:Archivo;font-weight:{w};src:url({src(w)});font-display:swap}}" for w in (400,600,700))+'</style>'
b=lambda w:'data:font/ttf;base64,'+base64.b64encode(open(f'{M}/fuentes/tipos/Archivo-{w}.ttf','rb').read()).decode()
open(A+'/pin.html','w').write(html(ff(lambda w:R(f'{M}/fuentes/tipos/Archivo-{w}.ttf'))+''.join(f'<link rel="stylesheet" href="{R(c)}">' for c in CSS),''.join(f'<script src="{R(j)}"></script>' for j in JS)))
open(M+'/fuentes/pin-istmeno.html','w').write(html(ff(b)+'<style>'+''.join(map(L,CSS))+'</style>','<script>'+'\n'.join(map(L,JS))+'</script>'))
