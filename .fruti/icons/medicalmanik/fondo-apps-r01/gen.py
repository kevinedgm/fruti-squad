# Fondo de luz para las apps, sin el amarillo del directorio: 3 propuestas sobre la portada y el Inicio del sistema. python3 gen.py → propuesta.html
import os, re
D = os.path.dirname(os.path.abspath(__file__)); P = D + '/../design-system/project/components/'
def saca(n):
    s = open(P + n + '/preview.html').read(); return re.search(r'<style>(.*?)</style>', s, re.S)[1], re.search(r'<body>(.*?)</body>', s, re.S)[1]
ci, inicio = saca('InicioEcosistema'); cc, portada = saca('Cover')
FONDOS = [  # clave, nombre, idea, css
 ('a', 'Luz azul y cian', 'Los dos colores de los sellos, en las mismas esquinas donde estaban los halos. Cian arriba a la derecha y azul abajo a la izquierda.',
  'radial-gradient(ellipse 60% 85% at 100% 0%,rgba(62,206,221,.34),transparent 72%),radial-gradient(ellipse 60% 85% at 0% 100%,rgba(35,72,153,.20),transparent 72%),#F5F7FB'),
 ('b', 'Cian y lavanda', 'El cian se queda y la lavanda del manual toma el lugar del amarillo. Tiene más ambiente y se parece menos a los sellos.',
  'radial-gradient(ellipse 60% 85% at 100% 0%,rgba(62,206,221,.34),transparent 72%),radial-gradient(ellipse 60% 85% at 0% 100%,rgba(145,145,233,.34),transparent 72%),#F5F7FB'),
 ('c', 'Franja de cielo', 'Una banda de azul a cian que nace arriba y se apaga hacia abajo. Las tarjetas quedan sobre fondo casi blanco.',
  'linear-gradient(180deg,rgba(245,247,251,0) 0,#F5F7FB min(340px,100%)),linear-gradient(90deg,#C3D0EC,#BDEBF1)')]
usa = lambda h: h.replace('<main', '<div').replace('</main>', '</div>').replace('<h1', '<h3').replace('</h1>', '</h3>').replace('href="#', 'tabindex="-1" data-h="')
CSS = ci.replace('h1{', '.home h3{') + '''
:root{color-scheme:light;--font-display:"Outfit",sans-serif;--font-sans:"Lexend",sans-serif}*{box-sizing:border-box}body{background:#fff!important;padding:0!important}
.pag{max-width:1120px;margin:auto;padding:40px 16px 72px;display:grid;gap:56px;grid-template-columns:minmax(0,1fr)}.pag h1,.pag h2{font-family:var(--font-display);font-weight:600;margin:0;line-height:1.2;letter-spacing:0;text-wrap:balance}.pag h1{font-size:clamp(28px,5vw,38px)}.pag h2{font-size:26px}
.pag .tx{margin:8px 0 0;max-width:66ch;color:#4A5674}section{display:grid;gap:18px;grid-template-columns:minmax(0,1fr)}section h4{font:600 16px/24px var(--font-display);margin:10px 0 -8px}
.cel{width:100%;max-width:390px;height:620px;overflow:hidden;border-radius:28px;border:1px solid #CBD3E1}.cel .home{border-radius:0;padding:20px 16px;min-height:620px}.cel .home h3{font-size:30px;line-height:34px}
.dos{display:grid;grid-template-columns:minmax(0,390px) minmax(0,1fr);gap:24px;align-items:start}.dos>div{display:grid;gap:18px;grid-template-columns:minmax(0,1fr)}@media(max-width:860px){.dos{grid-template-columns:minmax(0,1fr)}}
.port{border-radius:18px;overflow:hidden;border:1px solid #E1E6F0}.port .c{padding:28px 32px;display:grid;gap:18px}.port .top{display:flex}.port h3{margin:0;font:300 44px/48px var(--font-display);letter-spacing:-.03em}.port h3 span{font-weight:600}.port p{margin:0;color:#4A5674;font-size:15px;line-height:22px;max-width:520px}.port .s{display:flex;gap:12px;flex-wrap:wrap}.port .s img{width:52px;height:52px}
.app{color:var(--ink,#14213D)}@media(max-width:480px){.home{padding:20px 16px}.port .c{padding:24px 20px}.port h3{font-size:36px;line-height:40px}}
''' + ''.join(f'.f-{k} .home,.f-{k} .port{{background:{c}}}' for k, _, _, c in FONDOS)
sec = ''.join(f'''<section class="f-{k}"><div><h2>{i}. {n}</h2><p class="tx">{t}</p></div><div class="ini" inert>{usa(inicio)}</div>
<div class="dos"><div><h4>En celular</h4><div class="cel" inert>{usa(inicio)}</div></div><div><h4>En la portada</h4><div class="port" inert>{usa(portada)}</div></div></div></section>''' for i, (k, n, t, _) in enumerate(FONDOS, 1))
open(D + '/propuesta.html', 'w').write(f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Fondo para las apps · MedicalManik</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@300..700&family=Lexend:wght@300..700&display=swap"><style>{CSS}</style></head><body><main class="pag"><header><h1>Un fondo propio para las apps</h1><p class="tx">El amarillo se queda en el directorio. Estas tres opciones usan solo colores del manual de MedicalManik, sobre el Inicio y la portada actuales.</p></header>{sec}</main></body></html>''')
