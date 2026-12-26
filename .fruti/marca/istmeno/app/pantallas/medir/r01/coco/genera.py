# Arma medir.html (enlaza estilos) y fuentes/medir-istmeno.html (todo en un archivo, no versionado porque lleva la fuente).
import sys,os,base64,json; sys.dont_write_bytecode=True
A=os.path.dirname(os.path.abspath(__file__)); M=os.path.normpath(A+'/../../../../..'); C=M+'/app/componentes'; sys.path[:0]=[C+'/marca',C+'/armazon',C+'/iconos',C+'/dibujos']
from marca import JIC; from armazon import armazon,logo,cuenta; from iconos import icono; import dibujos
alerta='<svg class="i" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" aria-hidden="true"><circle cx="8" cy="8" r="6.5"/><path d="M8 4.8v3.8M8 11.2v.1"/></svg>'
atras='<svg class="i" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 3.5 5.5 8l4.5 4.5"/></svg>'
campo=lambda i,n,u,sig: f'''<div class="medida"><label for="{i}">{n}</label><div class="caja"><input id="{i}" name="{i}" type="text" inputmode="decimal" autocomplete="off" enterkeyhint="{sig}" aria-describedby="{i}-u {i}-ref problemas"><span id="{i}-u">{u}</span></div><small id="{i}-ref"></small></div>'''
CONT=f'''<div class="zona"><header class="cabecera"><div class="cabecera__barra"><div class="cabecera__logo">{logo()}</div>{cuenta(texto=False)}</div>
<div class="cabecera__texto"><h1 tabindex="-1">Medir</h1><p id="fecha"></p><p id="avance"></p></div>{JIC}</header>
<main id="contenido" tabindex="-1">
<div class="avisos" role="alert" hidden><div class="aviso" data-tono="aviso">{alerta}<div><b></b><span></span></div></div></div>
<section id="lista" aria-label="Tinas"></section>
<section id="toma" aria-labelledby="nombre-tina"><a class="enlace volver" href="#lista">{atras}Tinas</a>
<div class="toma__cabeza"><h2 id="nombre-tina" tabindex="-1"></h2><p id="lote"></p><p id="motivo" class="motivo"></p></div>
<form novalidate aria-labelledby="nombre-tina"><div class="medidas">{campo('brix','Azúcar','°Brix','next')}{campo('temp','Temperatura','°C','done')}</div>
<div id="problemas" role="status"></div><button type="submit" class="boton" id="guardar">Guardar</button></form>
<div class="lamina guardada" hidden></div>
<div class="lamina evolucion"><figure aria-labelledby="ev"><h3 id="ev">Cómo va bajando el azúcar</h3><figcaption id="lectura">°Brix por día</figcaption><svg class="grafica" aria-hidden="true"></svg></figure>
<details><summary>Ver todas las mediciones</summary><table><thead><tr><th scope="col">Día</th><th scope="col">°Brix</th><th scope="col">°C</th></tr></thead><tbody></tbody></table></details></div>
</section>
</main><p class="nota" role="status"></p><p id="voz" role="status" style="position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);margin:0"></p></div>'''
def html(css,js): return f'''<!doctype html>
<html lang="es-MX"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover, interactive-widget=resizes-content"><meta name="theme-color" content="#1B2026"><title>Medir · ISTMEÑO</title>
{css}</head><body>
{armazon('medir',CONT)}
<template id="icono-tina">{icono("tina")}</template>
<script type="application/json" id="dibujos">{json.dumps(dict(listo=dibujos.dia_cumplido(),vacio=dibujos.cuenco_vacio()))}</script>
{js}</body></html>'''
L=lambda f:open(f).read(); R=lambda f:os.path.relpath(f,A)
CSS=[M+'/final/istmeno-tokens.css']+[f'{C}/{x}.css' for x in ('base','armazon/armazon','pagina/pagina','cargador/cargador')]+[A+'/medir.css']; JS=[C+'/cargador/cargador.js',C+'/pagina/pagina.js',A+'/medir.js']
ff=lambda src:'<style>'+''.join(f"@font-face{{font-family:Archivo;font-weight:{w};src:url({src(w)});font-display:swap}}" for w in (400,600,700))+'</style>'
b=lambda w:'data:font/ttf;base64,'+base64.b64encode(open(f'{M}/fuentes/tipos/Archivo-{w}.ttf','rb').read()).decode()
open(A+'/medir.html','w').write(html(ff(lambda w:R(f'{M}/fuentes/tipos/Archivo-{w}.ttf'))+''.join(f'<link rel="stylesheet" href="{R(c)}">' for c in CSS),''.join(f'<script src="{R(j)}"></script>' for j in JS)))
open(M+'/fuentes/medir-istmeno.html','w').write(html(ff(b)+'<style>'+''.join(map(L,CSS))+'</style>','<script>'+'\n'.join(map(L,JS))+'</script>'))
