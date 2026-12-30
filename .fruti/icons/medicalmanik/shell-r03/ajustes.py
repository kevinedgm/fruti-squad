# Ajustes que comparten el shell y la guía: letra en rem, quiebres en rem y :hover solo donde hay cursor.
import re
# En uso en guía, shell y overlays desde 2026-12-30. También en tokens.json: si cambian aquí, design-system/apps_integracion.py los lleva.
FUENTE = 'IBM Plex Sans'; GF = 'family=IBM+Plex+Sans:wght@400;500;600;700'
TOKENS = {'aviso': '#B45309', 'aviso-soft': '#FFEDC7', 'on-aviso-soft': '#7C3F00'}
RAIZ = ':root{' + ''.join(f'--{k}:{v};' for k, v in TOKENS.items()) + f'--font-display:"{FUENTE}",system-ui,sans-serif;--font-sans:"{FUENTE}",system-ui,sans-serif}}'
_n = lambda m: f'{round(float(m[1]) / 16, 5):g}rem'
def letra(t):   # vale para CSS y para estilos en línea
    return re.sub(r'(?<![\w-])(font|font-size|line-height):([^;"}\']*)', lambda m: f'{m[1]}:' + re.sub(r'([\d.]+)px', _n, m[2]), t)
def quiebres(c): return re.sub(r'\((max|min)-width:([\d.]+)px\)', lambda m: f'({m[1]}-width:{round(float(m[2]) / 16, 5):g}rem)', c)
def cursor(c):
    def f(m):
        s, d = re.sub(r'/\*.*?\*/', '', m[1], flags=re.S).strip(), m[2]
        if ':hover' not in s: return m[0]
        p = [x.strip() for x in s.split(',')]; con = [x for x in p if ':hover' in x]; sin = [x for x in p if ':hover' not in x]
        return (f'{",".join(sin)}{{{d}}}' if sin else '') + f'@media(hover:hover){{{",".join(con)}{{{d}}}}}'
    return re.sub(r'([^{}]+)\{([^{}]*)\}', f, c)
css = lambda c: cursor(quiebres(c + RAIZ))
