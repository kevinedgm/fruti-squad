# Avatares para perfiles sin foto · r01 (2026-12-28). Uso: python3 gen.py → svg/<dra|dr|neutro>[-3x4|-mini].svg y png/
# Cuadro de luz de los sellos + figura sin rasgos con bata blanca. Mini: más cerca y sin estetoscopio, para 40 px o menos.
import os
D = os.path.dirname(os.path.abspath(__file__))
AZ, CI, BATA = '#234899', '#3ECEDD', '#FFFFFF'
PIEL, SOMBRA = '#B7C8EA', '#94ACDB'   # azules claros a propósito: no representan un tono de piel
CARA = 'M43 44 C43 30 50 24 60 24 C70 24 77 30 77 44 C77 58 69 68 60 68 C51 68 43 58 43 44 Z'
OREJAS = f'<g fill="{SOMBRA}"><circle cx="42" cy="49" r="4.2"/><circle cx="78" cy="49" r="4.2"/></g>'
FIG = {  # (pelo de atrás, orejas, pelo de adelante)
 'dra': ('M60 14 C41 14 34 28 34 45 C34 58 33 68 29 77 C28 80 30 83 33 83 L87 83 C90 83 92 80 91 77 C87 68 86 58 86 45 C86 28 79 14 60 14 Z', '',
         f'<path d="M66 22 C64 33 54 40 41 42 C40 47 41 52 42 56 C38 50 37 44 37 39 C38 25 47 17 60 17 C74 17 83 26 83 40 C83 46 81 52 78 56 C80 45 77 33 66 22 Z" fill="{AZ}"/>'),
 'dr': ('', OREJAS, f'<path d="M42.500 46 C37.500 40 36 30 41 23.500 C45 17.500 53 14 62 14 C75 14 83.500 22 83 34 C82.800 39 80 43 77.500 46 C77.500 41 76 37 73 33.500 C64 36 54 35 48 30.500 C44.500 34.500 43 40 42.500 46 Z" fill="{AZ}"/>'),
 'neutro': ('', OREJAS, f'<path d="M40.500 40 C39 24 47 14 60 14 C73 14 81 24 79.500 40 C67 35.500 53 35.500 40.500 40 Z" fill="{AZ}"/><path d="M42.500 34 C54 30 66 30 77.500 34" fill="none" stroke="{CI}" stroke-width="2.400" stroke-linecap="round"/>'),
}
def figura(n, mini):
    atras, orejas, frente = FIG[n]; w = 3 if mini else 2.4
    s = f'<path d="{atras}" fill="{AZ}"/>' if atras else ''
    s += f'<path d="M51 58 H69 V82 L60 92 L51 82 Z" fill="{SOMBRA}"/><path d="M46 80 L52 77 L60 88 L68 77 L74 80 L70 112 H50 Z" fill="{CI}"/>'
    s += f'<path d="M8 170 V122 C8 100 20 90 36 85 L50 78 L60 108 L70 78 L84 85 C100 90 112 100 112 122 V170 Z" fill="{BATA}"/>'
    s += f'<g fill="none" stroke="{AZ}" stroke-linejoin="round" stroke-linecap="round"><path d="M50 78 L41 89 L48 93 L45 98 L60 109 L75 98 L72 93 L79 89 L70 78 M60 109 V170" stroke-width="{w}"/>'
    if not mini: s += '<g stroke-width="2.800"><path d="M36.500 85.500 C32.500 93 32 98 34.500 102.500"/><path d="M83.500 85.500 C88 93 88 97 85.500 101.500"/><circle cx="84.500" cy="105.700" r="4"/><path d="M34.500 102.500 C30 104 28.500 107 29 111 M34.500 102.500 C39 104 40.500 107 40 111"/></g>'
    return s + f'</g>{orejas}<path d="{CARA}" fill="{PIEL}"/>{frente}'
VAR = {'': (120, 'translate(0 2)'), '-3x4': (160, 'translate(-12 13) scale(1.200)'), '-mini': (120, 'translate(-14.400 -9) scale(1.240)')}
def svg(n, v):
    H, t = VAR[v]; i = f'luz-{n}{v}'; r = f'<rect width="120" height="{H}" fill='
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 {H}" role="img" aria-label="Sin foto"><defs><radialGradient id="{i}" cx=".76" cy=".2" r=".6"><stop offset="0" stop-color="{CI}" stop-opacity=".45"/><stop offset="1" stop-color="{CI}" stop-opacity="0"/></radialGradient></defs>'
            f'{r}"#fff"/>{r}"#23439C" fill-opacity=".2"/>{r}"url(#{i})"/><g transform="{t}">{figura(n, v == "-mini")}</g></svg>')
if __name__ == '__main__':
    os.makedirs(D+'/svg', exist_ok=True)
    for n in FIG:
        for v in VAR: open(f'{D}/svg/{n}{v}.svg', 'w').write(svg(n, v))
