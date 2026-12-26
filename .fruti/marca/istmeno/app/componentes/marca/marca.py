# Cabecera de marca compartida (Entrada y PIN).
import sys,os,math
sys.path.insert(0,os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../../logo/l01'))
from logo import svg
y=lambda x:40.5-8*math.sin(2*math.pi*x/60)          # onda del símbolo: periodo 60, amplitud 8
# curvas por cuarto de periodo: larga (cubre monitores anchos) y ligera a la vez
_m=lambda x:-8*2*math.pi/60*math.cos(2*math.pi*x/60)*5
onda=f'M-1500 {y(-1500):.2f}'+''.join(f'C{x+5} {y(x)+_m(x):.2f} {x+10} {y(x+15)-_m(x+15):.2f} {x+15} {y(x+15):.2f}' for x in range(-1500,900,15))+'V140H-1500Z'
JIC=f'<svg class="jicara" viewBox="0 0 60 50" aria-hidden="true"><circle class="disco" cx="30" cy="30" r="30"/><path class="hoja" d="{onda}"/></svg>'
CABECERA=f'''<header class="marca"><div class="logo" role="img" aria-label="ISTMEÑO">{svg('horizontal',cs='var(--ist-a-marca)',cn='var(--ist-t-sobre-marca)')}</div><div class="franja" aria-hidden="true">{svg('horizontal',cs='var(--ist-a-marca)',cn='var(--ist-t-sobre-marca)')}</div>{JIC}</header>'''
