# Fondo sutil detrás del trabajo en las apps. node saca.cjs && python3 gen.py → propuesta.html
import os, re, json
D = os.path.dirname(os.path.abspath(__file__)); X = json.load(open(D + '/pantallas.json')); P = D + '/../design-system/project/components/InicioEcosistema/preview.html'
s = open(P).read(); ci = re.search(r'<style>(.*?)</style>', s, re.S)[1]; ini = re.search(r'<body>(.*?)</body>', s, re.S)[1].replace('<main', '<div').replace('</main>', '</div>')
ci = ci[ci.index('.home{'):].replace('h1{', '.home h1{')
f = lambda a, c: f'linear-gradient(180deg,rgba(245,247,251,0) 0,#F5F7FB 360px),linear-gradient(90deg,{a},{c}) #F5F7FB'
NIV = {'liso': '#F5F7FB', 'sutil': f('#E6ECF8', '#DFF3F7'), 'mas': f('#D9E2F4', '#CFEEF3')}
n = [0]
def pan(k):
    n[0] += 1; h = X[k]
    return re.sub(r'\b(id|aria-controls|href)="#?([\w-]+)"', lambda m: f'{m[1]}="{"#" if m[1] == "href" else ""}{m[2]}{n[0]}"', h).replace('<main', '<div').replace('</main>', '</div>').replace('<h1', '<h3').replace('</h1>', '</h3>').replace(' id="sh', ' data-i="sh')
marco = lambda k, cls='': f'<div class="sh-marco {cls}" inert>{pan(k)}</div>'
CSS = re.sub(r'body\{padding:16px[^}]*\}', '', X['css']).replace('.sh-cab h1', '.sh-cab h3') + ci + '''
*{box-sizing:border-box}body{background:#fff!important;margin:0;padding:0!important}.sh-marco{width:100%!important;max-width:none!important;margin:0!important}.sh-marco.cel{max-width:390px!important}.sh-marco.cel .sh{height:700px}.sh-marco.tab{max-width:834px!important}
.pag{max-width:1212px;margin:auto;padding:40px 16px 72px;display:grid;gap:32px;grid-template-columns:minmax(0,1fr)}.pag>header h1,.pag h2{font-family:var(--font-display);font-weight:600;margin:0;line-height:1.2;letter-spacing:0}.pag>header h1{font-size:clamp(28px,5vw,38px)}.pag h2{font-size:22px;margin-bottom:12px}.pag>header p{margin:8px 0 0;max-width:66ch;color:var(--muted)}
.niv{position:sticky;top:8px;z-index:30;border:1px solid var(--line-control);border-radius:14px;margin:0;padding:4px;background:#fff;display:flex;flex-wrap:wrap;gap:4px;width:fit-content;max-width:100%}.niv legend{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}.niv label{position:relative;display:flex;align-items:center;min-height:44px;padding:0 14px;border-radius:10px;font-size:15px}.niv input{position:absolute;inset:0;width:100%;height:100%;opacity:0;margin:0;cursor:pointer}.niv label:has(:checked){background:var(--manik);color:#fff}.niv label:has(:focus-visible){outline:2px solid var(--manik);outline-offset:2px}
.cels{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),390px));gap:24px}.sh-main,.home{background:var(--fondo)!important}.home h1{font-family:var(--font-display)}.sh-pag,.sh-foot{background:transparent}
''' + f'body{{--fondo:{NIV["sutil"]}}}' + ''.join(f'body:has(#n-{k}:checked){{--fondo:{v}}}' for k, v in NIV.items())
ra = ''.join(f'<label><input type="radio" name="n" id="n-{k}"{" checked" if k == "sutil" else ""}>{t}</label>' for k, t in [('liso', 'Liso, como hoy'), ('sutil', 'Sutil'), ('mas', 'Más presente')])
root = re.search(r':root\s*\{.*?\}', X['css'], re.S)
open(D + '/propuesta.html', 'w').write(f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Fondo sutil para las apps · MedicalManik</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@300..700&family=Lexend:wght@300..700&display=swap"><style>{CSS}</style></head><body><main class="pag"><header><h1>Un fondo sutil para trabajar encima</h1><p>Azul y cian muy tenues detrás del título, que se apagan antes de la mitad de la pantalla. Cambia la intensidad y mira las mismas pantallas.</p></header>
<fieldset class="niv"><legend>Intensidad del fondo</legend>{ra}</fieldset>
<section><h2>Expediente</h2>{marco("expediente")}</section>
<section><h2>En celular</h2><div class="cels">{marco("agenda", "cel")}{marco("impulsa", "cel")}</div></section>
<section><h2>Impulsa, sin barra lateral</h2>{marco("impulsa")}</section>
<section><h2>Inicio</h2><div inert>{ini}</div></section></main></body></html>''')
print(bool(root))
