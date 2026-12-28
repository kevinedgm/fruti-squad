import os,base64
D=os.path.dirname(os.path.abspath(__file__));u=lambda n:'data:image/svg+xml;base64,'+base64.b64encode(open(f'{D}/svg/{n}.svg').read().encode()).decode()
im=lambda n,w,h=0,c='',a='':f'<img class="{c}" src="{u(n)}" width="{w}" height="{h or w}" alt="{a}">'
A=[('dra','Dra.','Perfiles con tratamiento «Dra.»'),('dr','Dr.','Perfiles con tratamiento «Dr.»'),('neutro','Sin tratamiento','Cuando el perfil no indica «Dra.» ni «Dr.»')]
G=[('dra','Dra. Elena Prado','Cardiología'),('dr','Dr. Tomás Vidal','Pediatría'),('neutro','Alex Montes','Nutrición')]
gr=''.join(f'<figure>{im(n,240,0,"g","Avatar "+t)}<figcaption><b>{t}</b><span>{d}</span></figcaption></figure>' for n,t,d in A)
fi=''.join(f'<div class="ficha">{im(n+"-3x4",96,128,"v")}<div><b>{t}</b><span>{e}</span></div></div>' for n,t,e in G)
li=''.join(f'<li>{im(n+"-mini",40,0,"c")}<div><b>{t}</b><span>{e}</span></div></li>' for n,t,e in G)
ta=''.join('<div>'+''.join(im(n+('-mini' if z<=40 else ''),z,0,'c') for z in(96,64,40,32,24))+'</div>' for n,_,_ in A)
H=f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Avatares para perfiles sin foto</title><link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500&family=Lexend:wght@400;500&display=swap" rel="stylesheet">
<style>:root{{color-scheme:light;--tx:#14213D;--mu:#4A5674;--li:#E5E7EB}}*{{box-sizing:border-box}}body{{margin:0;background:#F9FAFB;color:var(--tx);font:400 16px/1.6 Lexend,system-ui,sans-serif}}main{{max-width:1040px;margin:auto;padding:40px 16px 72px;display:grid;gap:48px;grid-template-columns:minmax(0,1fr)}}h1,h2,p,figure,ul{{margin:0;padding:0}}h1,h2{{font-family:Outfit,system-ui,sans-serif;font-weight:500;text-wrap:balance}}h1{{font-size:clamp(28px,5vw,40px);line-height:1.15}}h2{{font-size:22px}}p{{max-width:66ch;color:var(--mu)}}header,section{{display:grid;gap:12px;grid-template-columns:minmax(0,1fr)}}b{{font-weight:500;display:block}}span{{color:var(--mu);font-size:14px;line-height:20px;display:block}}img{{display:block;flex:none}}
.gr{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:16px}}.g{{width:100%;height:auto;border-radius:6px}}figcaption{{padding-top:12px}}.c{{border-radius:50%;border:1px solid rgba(35,67,156,.2)}}.v{{border-radius:6px}}
.ficha,.caja{{background:#fff;border:1px solid var(--li);border-radius:6px;padding:16px}}.ficha{{display:flex;gap:16px;align-items:center}}.dos{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:16px}}ul{{list-style:none;display:grid;gap:12px}}li{{display:flex;gap:12px;align-items:center}}.ta{{display:grid;gap:16px}}.ta div{{display:flex;gap:14px;align-items:center;flex-wrap:wrap}}</style></head><body><main>
<header><h1>Avatares para perfiles sin foto</h1><p>Comparten la luz y el azul de los sellos. No llevan rasgos: se entiende que falta la foto y no parecen el retrato de alguien.</p></header>
<section aria-label="Avatares"><div class="gr">{gr}</div></section>
<section><h2>En la ficha del directorio</h2><div class="gr">{fi}</div></section>
<section><h2>En listas y barras</h2><p>Hasta 40 px se usa una versión más cercana y sin estetoscopio, que a ese tamaño se vuelve ruido.</p><div class="dos"><div class="caja"><ul>{li}</ul></div><div class="caja ta">{ta}</div></div></section></main></body></html>'''
open(D+'/avatares.html','w').write(H)
