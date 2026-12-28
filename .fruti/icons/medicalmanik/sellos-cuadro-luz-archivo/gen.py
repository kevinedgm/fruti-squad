# Manik · paquete final: sello madre, 6 productos y el identificador del ecosistema
# Uso: python3 gen.py <scratchpad>  → svg/ (color y una tinta, fondo transparente), tema.json, lamina.html
# Los cortes (separación de piezas, tarjeta de Grupos, línea a una tinta) son máscaras: el SVG sirve sobre cualquier fondo.
import sys, os, json, math, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from m_original import convertir, M_ORIGINAL  # M original (2026-11-05)
INTERIOR = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../sellos-i-r02/interiores.json')))  # dibujo propio de cada producto (2026-12-28)
S = sys.argv[1]; F = f'file://{S}/fuentes'
AZ, CI, PAPEL, TINTA, NOCHE = '#234899', '#00BDD0', '#F6F8FC', '#14213D', '#0F1C3F'
LINEA = 'M-6 63 L13 63 L27 12 L49 86 L71 25 L84 64 L106 64'
VB = '-8 -18 126 126'; r = 21
CUADRO = f'M{r} 0 H{100-r} A{r} {r} 0 0 1 100 {r} V{100-r} A{r} {r} 0 0 1 {100-r} 100 H{r} A{r} {r} 0 0 1 0 {100-r} V{r} A{r} {r} 0 0 1 {r} 0 Z'
PROD = {
 'MedicalManik': (CUADRO, '', '#234899', 'sello madre'),
 'Expediente': ('M0 -2 A10 10 0 0 1 10 -12 H38 C44 -12 46 -10 49 -6 L52 -2 C54 0 56 0 60 0 '
                f'H{100-r} A{r} {r} 0 0 1 100 {r} V{100-r} A{r} {r} 0 0 1 {100-r} 100 H{r} A{r} {r} 0 0 1 0 {100-r} Z', '', '#234899', 'médicos'),
 'Agenda': (CUADRO, 'M14 -10 V8 M86 -10 V8', '#007C8C', 'asistentes'),
 'Compras': (f'M{r} 0 H{100-r} A{r} {r} 0 0 1 100 {r} V100 L87.5 90 L75 100 L62.5 90 L50 100 L37.5 90 L25 100 L12.5 90 L0 100 V{r} A{r} {r} 0 0 1 {r} 0 Z', '', '#A15C07', 'compras y facturación'),
 'Farmacia': (CUADRO, 'M96 -7 V15 M85 4 H107', '#1B7F52', 'farmacia'),
 'Impulsa': (CUADRO, 'M88 12 L104 -4 M92 -4 H104 V8', '#504CA1', 'campañas de prevención y marketing'),
 'Grupos': (CUADRO, '', '#9D469E', 'administradores de clínicas y hospitales'),
}
def simbolo(p, mono=False):
    d, pieza, col, _ = PROD[p]; c = 'currentColor' if mono else col; k = p.lower()
    m = f'<mask id="m-{k}" maskUnits="userSpaceOnUse" x="-8" y="-18" width="126" height="126"><rect x="-8" y="-18" width="126" height="126" fill="#fff"/>'
    if pieza: m += f'<path d="{pieza}" fill="none" stroke="#000" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>'
    if mono: m += f'<path d="{LINEA}" fill="none" stroke="#000" stroke-width="13" stroke-linejoin="round"/>'
    m += '</mask>'
    defs = f'<defs><clipPath id="c-{k}"><path d="{d}"/></clipPath>{m}'
    cuerpo = ''
    if p == 'Grupos':
        defs += f'<mask id="g-{k}" maskUnits="userSpaceOnUse" x="-8" y="-18" width="126" height="126"><rect x="-8" y="-18" width="126" height="126" fill="#fff"/><path d="{d}" fill="#000" stroke="#000" stroke-width="10"/></mask>'
        cuerpo += f'<g mask="url(#g-{k})"><path transform="translate(12 -12)" d="{d}" fill="{c}"/></g>'  # la máscara en el grupo, fuera de la traslación
    defs += '</defs>'
    cuerpo += f'<g mask="url(#m-{k})"><path d="{d}" fill="{c}"/>'
    if not mono: cuerpo += f'<path clip-path="url(#c-{k})" d="{LINEA}" fill="none" stroke="{PAPEL}" stroke-width="13" stroke-linejoin="round"/>'
    cuerpo += '</g>'
    if pieza: cuerpo += f'<path d="{pieza}" fill="none" stroke="{c}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
    titulo = 'MedicalManik' if p == 'MedicalManik' else f'{p} Manik'
    s = convertir(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{VB}" role="img" aria-label="{titulo}"><title>{titulo}</title>{defs}{cuerpo}</svg>')[0]
    if k in INTERIOR: s = s.replace(f'd="{M_ORIGINAL}"', f'fill-rule="evenodd" d="{INTERIOR[k]}"')  # la M queda solo en el sello madre
    return s

ORDEN = [p for p in PROD if p != 'MedicalManik']
# Cuadro de luz (aprobado 2026-12-28): un solo color de marca. PROD conserva los colores anteriores solo para construir las siluetas.
# Aprobados 2026-12-28 para la pantalla Inicio; la silueta es el objeto mismo. Fuente: ../inicio-demo-r01/sellos.py
NUEVOS = {'DentalManik': ('dental', 'consultorio dental', (0,0,100,100)), 'ManikPrevent': ('prevent', 'promociones y campañas de prevención para pacientes', (0,0,100,93)), 'Mis suscripciones': ('suscripciones', 'planes, pagos y facturas de la cuenta', (0,0,100,80))}
TODOS = ORDEN + ['Administración'] + list(NUEVOS); ARCH = {p: NUEVOS[p][0] if p in NUEVOS else p.lower().replace('ó', 'o') for p in TODOS}
def fuente(k): return ('../inicio-demo-r01/svg/' if k in {v[0] for v in NUEVOS.values()} else '../sellos-i-r02/svg/') + k + '-1tinta.svg'
CAJA = {'expediente': (0,-12,100,100), 'agenda': (0,-15,100,100), 'compras': (0,0,100,100), 'farmacia': (0,-12,112,100), 'impulsa': (0,-9,109,100), 'grupos': (0,-12,112,100), 'administracion': (0,-12,108,100), **{v[0]: v[2] for v in NUEVOS.values()}}
def silueta(k): return open(fuente(k)).read().replace('currentColor', AZ)
def cuadro_luz(k):
    s = silueta(k); titulo = re.search(r'<title>.*?</title>', s)[0]; c = s[s.index('</title>') + 8:-6]; e = .265; x0, y0, x1, y1 = CAJA[k]
    # base blanca opaca debajo de la receta: sobre blanco se ve igual y aguanta fondos oscuros
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 46 46" role="img" aria-label="{titulo[7:-8]}">{titulo}<defs><radialGradient id="luz-{k}" cx=".76" cy=".2" r=".375"><stop offset="0" stop-color="#3ECEDD" stop-opacity=".25"/><stop offset="1" stop-color="#3ECEDD" stop-opacity="0"/></radialGradient></defs>'
            f'<rect width="46" height="46" rx="13" fill="#fff"/><rect width="46" height="46" rx="13" fill="#23439C" fill-opacity=".1"/><rect width="46" height="46" rx="13" fill="url(#luz-{k})"/><rect x=".5" y=".5" width="45" height="45" rx="12.5" fill="none" stroke="#23439C" stroke-opacity=".1"/>'
            f'<g transform="translate({23 - e*(x0+x1)/2:.2f} {23 - e*(y0+y1)/2:.2f}) scale({e})">{c}</g></svg>')
def ecosistema(mono=False):  # A · mosaico: emblema fijo de la familia (siempre seis cuadros, aunque haya más apps)
    c, g, x0 = 5.6, 1.6, 2.8; y0 = 12 - c - g / 2; out = ''
    for i, p in enumerate(ORDEN):
        x = x0 + (i % 3) * (c + g); y = y0 + (i // 3) * (c + g)
        out += f'<rect x="{x:.2f}" y="{y:.2f}" width="{c}" height="{c}" rx="1.6" fill="{"currentColor" if mono else AZ}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true">{out}</svg>'

os.makedirs('svg', exist_ok=True)
for suf, mono in (('', False), ('-1tinta', True)): open(f'svg/medicalmanik{suf}.svg', 'w').write(simbolo('MedicalManik', mono))
for k in ARCH.values():
    open(f'svg/{k}.svg', 'w').write(cuadro_luz(k)); open(f'svg/{k}-silueta.svg', 'w').write(silueta(k))
    open(f'svg/{k}-1tinta.svg', 'w').write(open(fuente(k)).read())
open('svg/ecosistema.svg', 'w').write(ecosistema())
open('svg/ecosistema-1tinta.svg', 'w').write(ecosistema(True))

def lum(h):
    c = [int(h[i:i+2], 16) / 255 for i in (1, 3, 5)]; c = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
def cr(a, b): la, lb = sorted([lum(a), lum(b)], reverse=True); return round((la + .05) / (lb + .05), 2)
tema = {'ecosistema': 'Ecosistema Manik', 'empresa': 'MedicalManik', 'patron_nombre': '<Producto> Manik',
        'linea': PAPEL, 'acento_marca': {'hex': CI, 'uso': 'acento gráfico; no como fondo de texto ni de producto (2.29:1 con blanco)'},
        'tinta': TINTA, 'noche': NOCHE,
        'productos': {p: {'hex': AZ, 'para': PROD[p][3] if p in PROD else NUEVOS[p][1] if p in NUEVOS else 'uso interno, equipo MedicalManik', 'contraste_blanco': cr(AZ, '#FFFFFF'), 'contraste_noche': cr(AZ, NOCHE)} for p in ['MedicalManik'] + TODOS}}
tema['cuadro_luz'] = {'css': 'radial-gradient(circle at 76% 20%, rgba(62,206,221,.25), transparent 34%), linear-gradient(rgba(35,67,156,.1), rgba(35,67,156,.1)), #fff', 'borde': '1px solid rgba(35,67,156,.1)', 'radio': '13px a 46px (28 % del lado)', 'silueta': AZ}
json.dump(tema, open('tema.json', 'w'), ensure_ascii=False, indent=2)

def img(f, z): return f'<img src="svg/{f}.svg" width="{z}" height="{z}">'
grande = ''.join(f'<figure>{img(ARCH.get(p, 'medicalmanik'), 92)}<figcaption>{"<b>MedicalManik</b>" if p == "MedicalManik" else f"<b>{p}</b>" if p in NUEVOS else f"<b>{p}</b> Manik"}</figcaption></figure>' for p in ['MedicalManik'] + TODOS)
tinta = ''.join(f'<span style="color:{TINTA}">{open(f"svg/{ARCH.get(p, "medicalmanik")}-1tinta.svg").read()}</span>' for p in ['MedicalManik'] + TODOS)
osc = ''.join(img(ARCH.get(p, 'medicalmanik'), 56) for p in ['MedicalManik'] + TODOS)
sil = ''.join(img(ARCH[p] + '-silueta', 28) for p in TODOS)
eco = f'<div class="eco">{img("ecosistema", 64)}<span style="color:{TINTA}" class="m">{ecosistema(True)}</span><div class="ew"><b>Ecosistema</b> Manik</div></div>'
open('lamina.html', 'w').write(f"""<!doctype html><html><head><meta charset="utf-8"><style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600&family=Lexend:wght@400;500&display=swap');
body{{margin:0;background:{PAPEL};color:{TINTA};font:14px/1.45 Lexend,sans-serif;padding:36px;width:1140px}}h1{{font:600 28px Outfit;color:{AZ};margin:0}}.i{{margin:2px 0 20px;color:#4A5674}}
section{{background:#fff;border:1px solid #E1E6F0;border-radius:16px;padding:20px 22px;margin-bottom:14px}}h2{{font:600 16px Outfit;color:{AZ};margin:0 0 14px}}
.row{{display:flex;flex-wrap:wrap;gap:20px 16px;align-items:end}}.row figure{{min-width:124px}}figure{{margin:0;display:grid;justify-items:center;gap:6px;font:13px Outfit;color:#4A5674;text-align:center}}figure b{{color:{TINTA};font-weight:600}}figure small{{display:block;font:11px Lexend;color:#8A93A8}}
.dos{{display:grid;grid-template-columns:1fr 1fr;gap:14px}}.f{{display:flex;gap:14px}}.f span svg,.f img{{width:56px;height:56px;display:block}}.f.chica img{{width:28px;height:28px}}.f{{flex-wrap:wrap}}.dark{{background:{NOCHE}}}.dark h2{{color:#fff}}
.eco{{display:flex;gap:22px;align-items:center}}.m svg{{width:64px;height:64px;display:block}}.ew{{font:30px Outfit;color:#4A5674}}.ew b{{color:{TINTA};font-weight:600}}
</style></head><body><h1>Ecosistema Manik · paquete final</h1><p class="i">Sello madre MedicalManik, diez aplicaciones en cuadro de luz y el identificador del ecosistema. Un solo color de marca.</p>
<section><h2>Sello madre y productos</h2><div class="row">{grande}</div></section>
<div class="dos"><section><h2>A una tinta</h2><div class="f">{tinta}</div></section><section class="dark"><h2>Sobre fondo oscuro</h2><div class="f">{osc}</div></section></div>
<section><h2>Silueta sola, para menos de 32 px</h2><div class="f chica">{sil}</div></section>
<section><h2>Identificador del ecosistema · color y una tinta</h2>{eco}</section></body></html>""")
print('ok')
