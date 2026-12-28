import os,base64
D=os.path.dirname(os.path.abspath(__file__));F=os.path.join(D,'../final')
rd=lambda p:open(p).read()
b64=lambda s:'data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode()
P=[('expediente','Expediente','La línea levanta una carpeta con su pestaña.'),('agenda','Agenda','La línea baja y sube como la palomita de una cita confirmada.'),('compras','Compras','La línea recorre un ticket; el corte de abajo son picos de pulso.'),('farmacia','Farmacia','La línea rodea la cruz, siempre en verde.'),('impulsa','Impulsa','El pulso toma altura y termina en flecha.'),('grupos','Grupos','Las dos cimas de la M se vuelven dos personas.'),('administracion','Administración','El engrane va montado sobre la línea.')]
new=lambda k:b64(rd(f'{D}/svg/{k}.svg')); old=lambda k:b64(rd(f'{F}/svg/{k}.svg'))
MAU=b64(rd(f'{F}/svg/medicalmanik.svg').replace('viewBox="-8 -18 126 126"','viewBox="0 0 100 100"'))
im=lambda s,z,a='':f'<img src="{s}" width="{z}" height="{z}" alt="{a}">'
t=lambda s:'<div class="t">'+''.join(im(s,z) for z in(72,40,24,16))+'</div>'
filas=''.join(f'<tr><th scope="row">{n}</th><td>{t(old(k))}</td><td>{t(new(k))}</td></tr>' for k,n,_ in P)
cards=''.join(f'<figure>{im(new(k),128,"Sello nuevo de "+n)}<figcaption><b>{n}</b><span>{d}</span></figcaption></figure>' for k,n,d in P)
sel=lambda f,m,c:f'<div class="sel {c}"><div class="cab">{im(m,28)}<span>Tus aplicaciones</span></div><div class="apps">'+''.join(f'<div>{im(f(k),52)}<span>{n}</span></div>' for k,n,_ in P[:6])+'</div></div>'
mono=''.join(rd(f'{D}/svg/{k}-1tinta.svg').replace('<svg ','<svg width="56" height="56" ',1) for k,_,_ in P)
H=f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Sellos: una línea, siete productos</title>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500&family=Lexend:wght@400;500&display=swap" rel="stylesheet">
<style>:root{{color-scheme:light;--tx:#14213D;--mu:#4A5674;--li:#E5E7EB}}*{{box-sizing:border-box}}body{{margin:0;background:#F9FAFB;color:var(--tx);font:400 16px/1.6 Lexend,system-ui,sans-serif}}main{{max-width:1120px;margin:auto;padding:40px 16px 72px;display:grid;gap:48px;grid-template-columns:minmax(0,1fr)}}h1,h2,p,figure{{margin:0}}h1,h2{{font-family:Outfit,system-ui,sans-serif;font-weight:500;text-wrap:balance}}h1{{font-size:clamp(28px,5vw,40px);line-height:1.15}}h2{{font-size:22px;margin-bottom:16px}}p{{max-width:68ch;color:var(--mu)}}img,svg{{display:block;flex:none}}
header{{display:grid;gap:12px}}.ori{{display:grid;grid-template-columns:auto 1fr;gap:28px;align-items:center;background:#fff;border:1px solid var(--li);border-radius:6px;padding:24px}}.ori ul{{margin:0;padding-left:20px;display:grid;gap:8px}}
.g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}}.g figure{{background:#fff;border:1px solid var(--li);border-radius:6px;padding:20px;display:grid;gap:16px;align-content:start}}figcaption{{display:grid;gap:4px}}figcaption b,th{{font-weight:500}}figcaption span{{font-size:14px;line-height:20px;color:var(--mu)}}
.tw{{overflow-x:auto;background:#fff;border:1px solid var(--li);border-radius:6px}}table{{border-collapse:collapse;width:100%;min-width:660px}}th,td{{text-align:left;padding:14px 16px;border-bottom:1px solid var(--li)}}tr:last-child>*{{border-bottom:0}}.t{{display:flex;gap:14px;align-items:flex-end}}
.dos{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:12px}}.sel{{background:#fff;border:1px solid var(--li);border-radius:6px;padding:20px}}.osc{{background:#0F1C3F;color:#fff;border-color:#0F1C3F}}.cab{{display:flex;gap:10px;align-items:center;margin-bottom:20px}}.apps{{display:grid;grid-template-columns:repeat(3,1fr);gap:20px 8px}}.apps div{{display:grid;justify-items:center;gap:8px;font-size:14px}}.nom{{font-size:14px;margin-bottom:8px}}
.mono{{display:flex;flex-wrap:wrap;gap:18px;background:#fff;border:1px solid var(--li);border-radius:6px;padding:20px}}@media(max-width:560px){{.ori{{grid-template-columns:1fr}}}}</style></head><body><main>
<header><h1>Una línea, siete productos</h1><p>Propuesta de rediseño de los sellos. La M queda solo en el sello de MedicalManik. En cada aplicación, la misma línea del logo dibuja lo que hace el producto.</p></header>
<section class="ori">{im(MAU,150,"Sello original de MedicalManik")}<div><h2>Lo que se toma del logo original</h2><ul><li>El cuadro completo, sin pestañas ni piezas que se salgan.</li><li>La línea entra por el borde izquierdo a la misma altura y con el mismo grosor.</li><li>Cimas planas, esquinas apenas redondeadas y rincones cerrados.</li></ul></div></section>
<section><h2>Los siete sellos</h2><div class="g">{cards}</div></section>
<section><h2>Hoy y propuesta, a 72, 40, 24 y 16 px</h2><div class="tw" tabindex="0" role="region" aria-label="Comparación por producto"><table><thead><tr><th scope="col">Aplicación</th><th scope="col">Hoy</th><th scope="col">Propuesta</th></tr></thead><tbody>{filas}</tbody></table></div></section>
<section><h2>En el selector de aplicaciones</h2><div class="dos"><div><p class="nom">Hoy</p>{sel(old,old("medicalmanik"),"")}</div><div><p class="nom">Propuesta</p>{sel(new,MAU,"")}</div><div><p class="nom">Propuesta sobre fondo oscuro</p>{sel(new,MAU,"osc")}</div></div></section>
<section><h2>A una tinta</h2><div class="mono">{mono}</div></section></main></body></html>'''
open(f'{D}/propuesta.html','w').write(H)
