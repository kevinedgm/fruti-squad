import os, base64
D=os.path.dirname(os.path.abspath(__file__)); F=os.path.join(D,'../sellos-i-r02/svg')
u=lambda p:'data:image/svg+xml;base64,'+base64.b64encode(open(p).read().encode()).decode()
A=[('expediente','Expediente'),('agenda','Agenda'),('compras','Compras'),('farmacia','Farmacia'),('impulsa','Impulsa'),('grupos','Grupos'),('administracion','Administración')]
P=[(1,'Cuadro de luz','Tu fondo tal cual, con la silueta en azul encima. El cuadro es igual en todos y la silueta dice qué aplicación es.','Es tu CSS sin cambios. A menos de 32 px la silueta queda muy chica.'),
(2,'Silueta de luz','El fondo de luz llena la propia silueta: la carpeta, el calendario o el ticket son el cuadro. El dibujo va en azul.','Se marcó más el borde que en tu CSS, porque la forma depende de él.'),
(3,'Azul y cian','Silueta en azul sólido y dibujo en cian. Los dos colores de marca, sin degradado.','Tiene el contraste más bajo entre dibujo y fondo de las opciones planas, 4.5 a 1.'),
(4,'Azul con luz','Silueta en azul con un brillo cian arriba a la derecha, como la luz de tu CSS. El dibujo va en blanco.','Es la más cercana a los sellos de hoy.'),
(5,'Cuadro azul','El cuadro es azul con luz y la silueta va en blanco. Es la opción 1 invertida.','La de más peso visual; sirve para el ícono instalado en el teléfono.')]
im=lambda s,z,a='':f'<img src="{s}" width="{z}" height="{z}" alt="{a}">'
f=lambda n,k:u(f'{D}/svg/{n}-{k}.svg') if n else u(f'{F}/{k}.svg')
z=lambda n:46 if n in(1,5) else 54
def sel(n,c=''): return f'<div class="sel {c}">'+''.join(f'<div>{im(f(n,k),z(n))}<span>{t}</span></div>' for k,t in A[:6])+'</div>'
def bloque(n,t,d,o): return f'<section><h2>{n} · {t}</h2><p>{d}</p><div class="fila">'+''.join(im(f(n,k),92 if n in(1,5) else 108,x) for k,x in A)+f'</div><div class="dos"><div><p class="nom">En el selector, a tamaño real</p>{sel(n)}</div><div><p class="nom">A 32, 24 y 16 px</p><div class="chi">'+''.join('<div>'+''.join(im(f(n,k),s) for k,_ in A)+'</div>' for s in(32,24,16))+f'</div></div></div><p class="ojo">{o}</p></section>'
H=f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Sellos en un solo color: cinco propuestas</title>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500&family=Lexend:wght@400;500&display=swap" rel="stylesheet">
<style>:root{{color-scheme:light;--tx:#14213D;--mu:#4A5674;--li:#E5E7EB}}*{{box-sizing:border-box}}body{{margin:0;background:#F9FAFB;color:var(--tx);font:400 16px/1.6 Lexend,system-ui,sans-serif}}main{{max-width:1080px;margin:auto;padding:40px 16px 72px;display:grid;gap:56px;grid-template-columns:minmax(0,1fr)}}h1,h2,p{{margin:0}}h1,h2{{font-family:Outfit,system-ui,sans-serif;font-weight:500;text-wrap:balance}}h1{{font-size:clamp(28px,5vw,40px);line-height:1.15}}h2{{font-size:24px;line-height:1.3}}p{{max-width:68ch;color:var(--mu)}}img{{display:block;flex:none}}header,section{{display:grid;gap:12px;grid-template-columns:minmax(0,1fr)}}
.fila{{display:flex;flex-wrap:wrap;gap:20px;align-items:center;background:#fff;border:1px solid var(--li);border-radius:6px;padding:24px}}
.dos{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:12px}}.dos>div{{display:grid;gap:8px;grid-template-rows:auto 1fr}}.nom,.ojo{{font-size:14px;line-height:20px}}
.sel{{background:#fff;border:1px solid var(--li);border-radius:6px;padding:24px 12px;display:grid;grid-template-columns:repeat(3,1fr);gap:20px 8px;color:var(--tx)}}.sel div{{display:grid;justify-items:center;align-content:end;gap:8px;font-size:14px}}
.chi{{background:#fff;border:1px solid var(--li);border-radius:6px;padding:24px;display:grid;gap:20px;align-content:center}}.chi div{{display:flex;gap:14px;align-items:center;flex-wrap:wrap}}</style></head><body><main>
<header><h1>Sellos en un solo color</h1><p>Cinco formas de vestir los mismos sellos con el azul y el cian de MedicalManik. Las siluetas y los dibujos no cambian; ya no hay un color por aplicación.</p><p class="nom" style="margin-top:12px">Hoy, un color por aplicación</p>{sel(0)}</header>
{''.join(bloque(*p) for p in P)}</main></body></html>'''
open(f'{D}/propuesta.html','w').write(H)
