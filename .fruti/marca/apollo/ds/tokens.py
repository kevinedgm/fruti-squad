"""Capa de sistema de diseño de Apollo: define los tokens, verifica contrastes sobre cada superficie real
y escribe apollo-ds.css + contrastes.json. Uso: python3 tokens.py  (desde .fruti/marca/apollo/ds)"""
import json, sys
sys.path.insert(0, '/home/user/sello/skills/sello/scripts')
from sello_comun import contraste as C

def mix(a, b, t):  # t = proporción de b
    a = [int(a[i:i+2], 16) for i in (1, 3, 5)]; b = [int(b[i:i+2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{round(x*(1-t)+y*t):02X}' for x, y in zip(a, b))

T = {
 'claro': dict(papel='#F4F3F8', superficie='#FFFFFF', superficie_2='#ECEAF3', linea='#DEDCE8', borde_control='#858199',
               texto='#0B0A14', texto_2='#565468', marca='#6D28D9', sobre_marca='#FFFFFF', marca_hover='#5B21B6',
               exito='#15703A', error='#B33A0C', aviso='#8A5300', suave=0.10),
 'oscuro': dict(papel='#07061A', superficie='#120F2A', superficie_2='#1B1738', linea='#2A2547', borde_control='#706A92',
               texto='#EEEAF8', texto_2='#A9A6BC', marca='#A585FF', sobre_marca='#07061A', marca_hover='#BBA3FF',
               exito='#4ADE80', error='#FF8A5C', aviso='#FBBF24', suave=0.16),
}
filas, ok = [], True
def chk(tema, que, a, b, minimo):
    global ok
    r = C(a, b); filas.append(dict(tema=tema, par=que, a=a, b=b, ratio=round(r, 2), minimo=minimo, cumple=r >= minimo)); ok &= r >= minimo
for tema, t in T.items():
    for sup in ('papel', 'superficie', 'superficie_2'):
        chk(tema, f'texto sobre {sup}', t['texto'], t[sup], 4.5)
        chk(tema, f'texto_2 sobre {sup}', t['texto_2'], t[sup], 4.5)
        chk(tema, f'marca (enlace, foco) sobre {sup}', t['marca'], t[sup], 4.5)
        chk(tema, f'borde de control sobre {sup}', t['borde_control'], t[sup], 3.0)
    chk(tema, 'texto del botón primario', t['sobre_marca'], t['marca'], 4.5)
    chk(tema, 'texto del botón primario (hover)', t['sobre_marca'], t['marca_hover'], 4.5)
    for e in ('exito', 'error', 'aviso'):
        s = mix(t['superficie'], t[e], t['suave']); t[e + '_suave'] = s
        chk(tema, f'{e} sobre su fondo suave', t[e], s, 4.5)
        chk(tema, f'{e} sobre superficie', t[e], t['superficie'], 4.5)
        chk(tema, f'{e} sobre papel', t[e], t['papel'], 4.5)
    t['neutro_suave'] = mix(t['superficie'], t['texto_2'], t['suave'])
    chk(tema, 'apagado (texto_2) sobre su fondo suave', t['texto_2'], t['neutro_suave'], 4.5)
    t['marca_suave'] = mix(t['superficie'], t['marca'], t['suave'])
    chk(tema, 'despegando (marca) sobre su fondo suave', t['marca'], t['marca_suave'], 4.5)

def vars_(t):
    n = {'papel':'fondo','superficie':'superficie','superficie_2':'superficie-2','linea':'linea','borde_control':'borde-control',
         'texto':'texto','texto_2':'texto-2','marca':'marca','sobre_marca':'sobre-marca','marca_hover':'marca-hover','marca_suave':'marca-suave',
         'exito':'exito','exito_suave':'exito-suave','error':'error','error_suave':'error-suave','aviso':'aviso','aviso_suave':'aviso-suave','neutro_suave':'neutro-suave'}
    return '\n'.join(f'  --ap-{v}: {t[k]};' for k, v in n.items())
fijos = """  --ap-font: var(--apollo-font, "Sora", ui-sans-serif, system-ui, sans-serif);
  --ap-mono: var(--apollo-font-mono, "JetBrains Mono", ui-monospace, monospace);
  /* Escala tipográfica (app de escritorio, densa) */
  --ap-t-meta: 500 12px/1.4 var(--ap-mono);
  --ap-t-pequena: 400 13px/1.45 var(--ap-font);
  --ap-t-ui: 400 14px/1.45 var(--ap-font);
  --ap-t-texto: 400 16px/1.55 var(--ap-font);
  --ap-t-seccion: 600 20px/1.25 var(--ap-font);
  --ap-t-pantalla: 700 24px/1.2 var(--ap-font);
  --ap-t-display: 700 32px/1.1 var(--ap-font);
  /* Espaciado (base 4) */
  --ap-e-1: 4px; --ap-e-2: 8px; --ap-e-3: 12px; --ap-e-4: 16px; --ap-e-5: 24px; --ap-e-6: 32px; --ap-e-7: 48px;
  /* Radios: casi rectos, como el símbolo */
  --ap-r-insignia: 4px; --ap-r-control: 6px; --ap-r-tarjeta: 10px;
  /* Foco visible (WCAG 2.4.7 / 2.4.13): 2 px en el color de marca, separado 2 px */
  --ap-foco: 2px solid var(--ap-marca); --ap-foco-sep: 2px;
  /* Altura de controles: 32 px (≥24 px, WCAG 2.5.8) */
  --ap-alto-control: 32px;
  --ap-mov-rapido: 120ms; --ap-mov-base: 200ms;
  /* Mapa a Grana (supuesto: el proyecto usa Grana) */
  --g-color-success: var(--ap-exito); --g-color-danger: var(--ap-error); --g-color-warning: var(--ap-aviso);"""
css = f"""/* Apollo · capa de sistema de diseño. Generado por ds/tokens.py; no editar a mano.
   Se carga después de final/apollo-marca.css. Colores de estado: semáforo (activo = verde; el violeta es la ignición). */
:root {{
{fijos}
{vars_(T['claro'])}
  --ap-sombra: 0 1px 2px rgba(11,10,20,.06), 0 4px 12px rgba(11,10,20,.06);
}}
@media (prefers-color-scheme: dark) {{
  :root:not([data-theme="light"]) {{
{vars_(T['oscuro'])}
  --ap-sombra: none;
  }}
}}
:root[data-theme="dark"] {{
{vars_(T['oscuro'])}
  --ap-sombra: none;
}}
"""
open('apollo-ds.css', 'w').write(css)
json.dump(dict(cumple_todo=ok, pares=filas, tokens=T), open('contrastes.json', 'w'), ensure_ascii=False, indent=1)
for f in filas:
    if not f['cumple']: print('NO', f)
print('pares', len(filas), 'todos cumplen' if ok else 'HAY FALLOS')
