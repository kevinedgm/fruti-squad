# Armazón compartido por todas las pantallas de trabajo: navegación, cuenta y zona principal.
import sys,os
A=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A+'/../iconos',A+'/../../logo/l01']
from iconos import icono
from logo import svg,simbolo,camino
# (id, nombre, icono, solo en riel y barra lateral)
DESTINOS=[('inicio','Hoy','inicio',0),('produccion','Producción','agave',0),('medir','Medir','medir',0),('lotes','Lotes','botella',1),('mas','Más','mas',0)]
def logo(): return svg('horizontal',cs='var(--ist-a-marca)',cn='var(--ist-t-sobre-marca)')
def corto():
    g=simbolo(100); b=g.bounds; return f'<svg class="corto" viewBox="0 0 {b[2]:.1f} {b[3]:.1f}" role="img" aria-label="ISTMEÑO"><path fill="var(--ist-a-marca)" d="{camino(g.simplify(.05))}"/></svg>'
def cuenta(nombre='Laura M.',ini='LM',texto=True): return f'<button type="button" class="cuenta" aria-label="Cuenta de {nombre}"><i aria-hidden="true">{ini}</i>{f"<span>{nombre}</span>" if texto else ""}</button>'
def armazon(activo,contenido):
    li=''.join(f'<li{" class=solo-amplio" if s else ""}><a class="nav__destino" href="#{i}" data-destino="{n}"{" aria-current=page" if i==activo else ""}><i>{icono(k)}</i>{n}</a></li>' for i,n,k,s in DESTINOS)
    return f'''<a class="saltar" href="#contenido">Ir al contenido</a>
<div class="app"><nav class="nav" aria-label="Principal"><div class="nav__marca">{logo().replace('<svg ','<svg class="completo" ',1)}{corto()}</div><ul>{li}</ul>{cuenta()}</nav>
{contenido}</div>'''
