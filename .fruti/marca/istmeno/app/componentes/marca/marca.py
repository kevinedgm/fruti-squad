# Cabecera de marca compartida (Entrada y PIN).
import sys,os,math
sys.path.insert(0,os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../../logo/l01'))
from logo import svg
y=lambda x:40.5-8*math.sin(2*math.pi*x/60)          # onda del símbolo: periodo 60, amplitud 8
onda='M'+'L'.join(f'{x} {y(x):.2f}' for x in [k*.75-300 for k in range(881)])+'V140H-300Z'
JIC=f'<svg class="jicara" viewBox="0 0 60 50" aria-hidden="true"><circle class="disco" cx="30" cy="30" r="30"/><path class="hoja" d="{onda}"/></svg>'
CABECERA=f'''<header class="marca"><div class="logo" role="img" aria-label="ISTMEÑO">{svg('horizontal',cs='var(--ist-a-marca)',cn='var(--ist-t-sobre-marca)')}</div><div class="franja" aria-hidden="true">{svg('horizontal',cs='var(--ist-a-marca)',cn='var(--ist-t-sobre-marca)')}</div>{JIC}</header>'''
