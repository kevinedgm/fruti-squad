# Arma entrada.html (enlaza tokens) y fuentes/entrada-ISTMEÑO.html (todo en un archivo, no versionado porque lleva la fuente).
import sys,os,math,base64,re; sys.dont_write_bytecode=True
A=os.path.dirname(os.path.abspath(__file__)); M=os.path.normpath(A+'/../../../../..'); sys.path.insert(0,M+'/app/logo/l01')
from logo import svg
y=lambda x:40.5-8*math.sin(2*math.pi*x/60)          # onda del símbolo: periodo 60, amplitud 8
onda='M'+'L'.join(f'{x} {y(x):.2f}' for x in [k*.75-180 for k in range(561)])+'V140H-180Z'
JIC=f'<svg class="jicara" viewBox="0 0 60 50" aria-hidden="true"><circle class="disco" cx="30" cy="30" r="30"/><path class="hoja" d="{onda}"/></svg>'
car=open(M+'/app/isotipo/i05/jicara-cargando.svg').read().replace('<svg ','<svg data-x ',1)
alerta='<svg class="i" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" aria-hidden="true"><circle cx="8" cy="8" r="6.5"/><path d="M8 4.8v3.8M8 11.2v.1"/></svg>'
def campo(id,et,attrs,extra=''): return f'''<div class="campo" id="campo-{id}"><label for="{id}">{et}</label><div class="caja"><input id="{id}" name="{id}" {attrs} aria-describedby="{id}-falta">{extra}</div><p class="falta" id="{id}-falta" hidden>{alerta}<span></span></p></div>'''
def html(css,js): return f'''<!doctype html>
<html lang="es-MX"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover, interactive-widget=resizes-content"><meta name="theme-color" content="#1B2026"><title>Entrar · ISTMEÑO</title>
{css}</head><body>
<div class="entrada" data-estado="reposo">
<header class="marca"><div class="nombre">{svg('nombre')}</div><div class="franja" aria-hidden="true">{svg('horizontal',cs='var(--ist-a-marca)',cn='var(--ist-t-sobre-marca)')}</div>{JIC}</header>
<main class="panel"><form class="forma" novalidate>
<h1>Entrar</h1>
<div class="persona" hidden><span></span><button type="button" class="enlace">No soy yo</button></div>
<div role="alert"><div class="aviso" hidden>{alerta}<div><b></b><span></span></div></div></div>
{campo('correo','Correo','type="email" autocomplete="username" inputmode="email" autocapitalize="none" spellcheck="false" enterkeyhint="next" required')}
{campo('clave','Contraseña','type="password" autocomplete="current-password" autocapitalize="none" spellcheck="false" enterkeyhint="go" required','<button type="button" class="enlace" id="ver" aria-label="Mostrar contraseña">Mostrar</button>')}
<a class="enlace olvido" href="#">Olvidé mi contraseña</a>
<button class="boton" type="submit"><i class="gira" hidden>{car}</i><i class="hecho" hidden><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m3.5 8.5 3 3 6-7"/></svg></i><span>Entrar</span></button>
<p id="voz" role="status" style="position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);margin:0"></p>
</form></main></div>
{js}</body></html>'''
L=lambda f:open(f).read()
ff=lambda src:'<style>'+''.join(f"@font-face{{font-family:Archivo;font-weight:{w};src:url({src(w)});font-display:swap}}" for w in (400,600,700))+'</style>'
open(A+'/entrada.html','w').write(html(ff(lambda w:f'../../../../../fuentes/tipos/Archivo-{w}.ttf')+'<link rel="stylesheet" href="../../../../../final/istmeno-tokens.css"><link rel="stylesheet" href="../../../../componentes/base.css"><link rel="stylesheet" href="entrada.css">','<script src="entrada.js"></script>'))
b=lambda w:'data:font/ttf;base64,'+base64.b64encode(open(f'{M}/fuentes/tipos/Archivo-{w}.ttf','rb').read()).decode()
open(M+'/fuentes/entrada-istmeno.html','w').write(html(ff(b)+f"<style>{L(M+'/final/istmeno-tokens.css')}{L(M+'/app/componentes/base.css')}{L(A+'/entrada.css')}</style>",f"<script>{L(A+'/entrada.js')}</script>"))
