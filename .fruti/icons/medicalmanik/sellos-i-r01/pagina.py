import os,base64
D=os.path.dirname(os.path.abspath(__file__));F=os.path.join(D,'../final')
rd=lambda p:open(p).read()
b64=lambda s:'data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode()
P=[('expediente','Expediente','Carpeta con los renglones de una nota.'),('agenda','Agenda','Calendario con la cita confirmada.'),('compras','Compras','Ticket con concepto, cantidad e importe.'),('farmacia','Farmacia','Cápsula, con la cruz en verde.'),('impulsa','Impulsa','Tendencia que sube hacia la flecha.'),('grupos','Grupos','Dos personas sobre dos tarjetas.'),('administracion','Administración','Controles de ajuste, con el engrane.')]
new=lambda k:b64(rd(f'{D}/svg/propio-{k}.svg')); lat=lambda k:b64(rd(f'{D}/svg/latido-{k}.svg')); old=lambda k:b64(rd(f'{F}/svg/{k}.svg'))
im=lambda s,z,a='':f'<img src="{s}" width="{z}" height="{z}" alt="{a}">'
t=lambda s:'<div class="t">'+''.join(im(s,z) for z in(72,32,24,16))+'</div>'
filas=''.join(f'<tr><th scope="row">{n}</th><td>{t(old(k))}</td><td>{t(new(k))}</td><td>{t(lat(k))}</td></tr>' for k,n,_ in P)
cards=''.join(f'<figure>{im(new(k),128,"Sello de "+n+", opción 1")}<figcaption><b>{n}</b><span>{d}</span></figcaption></figure>' for k,n,d in P)
sel=lambda f,m,c:f'<div class="sel {c}"><div class="cab">{im(m,28)}<span>Tus aplicaciones</span></div><div class="apps">'+''.join(f'<div>{im(f(k),52)}<span>{n}</span></div>' for k,n,_ in P[:6])+'</div></div>'
mono=''.join(rd(f'{D}/svg/propio-{k}-1tinta.svg').replace('<svg ','<svg width="64" height="64" ',1) for k,_,_ in P)
H=f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Sellos: los de hoy, sin repetir la M</title>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500&family=Lexend:wght@400;500&display=swap" rel="stylesheet">
<style>:root{{color-scheme:light;--tx:#14213D;--mu:#4A5674;--li:#E5E7EB}}*{{box-sizing:border-box}}body{{margin:0;background:#F9FAFB;color:var(--tx);font:400 16px/1.6 Lexend,system-ui,sans-serif}}main{{max-width:1120px;margin:auto;padding:40px 16px 72px;display:grid;gap:48px;grid-template-columns:minmax(0,1fr)}}h1,h2,p,figure{{margin:0}}h1,h2{{font-family:Outfit,system-ui,sans-serif;font-weight:500;text-wrap:balance}}h1{{font-size:clamp(28px,5vw,40px);line-height:1.15}}h2{{font-size:22px;margin-bottom:16px}}p{{max-width:68ch;color:var(--mu)}}img,svg{{display:block;flex:none}}
header{{display:grid;gap:12px}}.ori{{display:grid;grid-template-columns:auto 1fr;gap:28px;align-items:center;background:#fff;border:1px solid var(--li);border-radius:6px;padding:24px}}.ori ul{{margin:0;padding-left:20px;display:grid;gap:8px}}
.g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}}.g figure{{background:#fff;border:1px solid var(--li);border-radius:6px;padding:20px;display:grid;gap:16px;align-content:start}}figcaption{{display:grid;gap:4px}}figcaption b,th{{font-weight:500}}figcaption span{{font-size:14px;line-height:20px;color:var(--mu)}}
.tw{{overflow-x:auto;background:#fff;border:1px solid var(--li);border-radius:6px}}table{{border-collapse:collapse;width:100%;min-width:900px}}th,td{{text-align:left;padding:14px 16px;border-bottom:1px solid var(--li)}}tr:last-child>*{{border-bottom:0}}.t{{display:flex;gap:14px;align-items:flex-end}}
.dos{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:12px}}.sel{{background:#fff;border:1px solid var(--li);border-radius:6px;padding:20px}}.osc{{background:#0F1C3F;color:#fff;border-color:#0F1C3F}}.cab{{display:flex;gap:10px;align-items:center;margin-bottom:20px}}.apps{{display:grid;grid-template-columns:repeat(3,1fr);gap:20px 8px}}.apps div{{display:grid;justify-items:center;gap:8px;font-size:14px}}.nom{{font-size:14px;margin-bottom:8px}}
.mono{{display:flex;flex-wrap:wrap;gap:18px;background:#fff;border:1px solid var(--li);border-radius:6px;padding:20px}}@media(max-width:560px){{.ori{{grid-template-columns:1fr}}}}</style></head><body><main>
<header><h1>Los sellos de hoy, sin repetir la M</h1><p>Las siluetas y los colores no cambian. La M queda solo en el sello de MedicalManik y en las aplicaciones se sustituye lo que va adentro. Dos opciones: cada producto con su propio dibujo, o el mismo latido corto en todos.</p></header>
<section><h2>Opción 1 · Cada producto, su propio dibujo</h2><div class="g">{cards}</div></section>
<section><h2>Hoy y las dos opciones, a 72, 32, 24 y 16 px</h2><div class="tw" tabindex="0" role="region" aria-label="Comparación por producto"><table><thead><tr><th scope="col">Aplicación</th><th scope="col">Hoy</th><th scope="col">1 · Su propio dibujo</th><th scope="col">2 · Un latido</th></tr></thead><tbody>{filas}</tbody></table></div></section>
<section><h2>En el selector de aplicaciones</h2><div class="dos"><div><p class="nom">Hoy</p>{sel(old,old("medicalmanik"),"")}</div><div><p class="nom">1 · Su propio dibujo</p>{sel(new,old("medicalmanik"),"")}</div><div><p class="nom">2 · Un latido</p>{sel(lat,old("medicalmanik"),"")}</div></div></section>
<section><h2>Opción 1 a una tinta</h2><div class="mono">{mono}</div></section></main></body></html>'''
open(f'{D}/propuesta.html','w').write(H)
