# Ajustes que comparten el shell y la guía: letra en rem, quiebres en rem y :hover solo donde hay cursor.
import re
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
css = lambda c: cursor(quiebres(c))
