# Directorio Manik · avatares sin foto. Desde 2026-12-28 vienen de ../avatares-r01 (cuadro de luz, bata blanca).
# Reemplazan a la silueta gris de 2026-11-04 (en el historial de git). Uso: python3 avatares.py
import os, shutil
D = os.path.dirname(os.path.abspath(__file__))
for a, b in (('mujer', 'dra'), ('hombre', 'dr'), ('neutro', 'neutro')):
    for v, w in (('', '-3x4'), ('-mini', '-mini')): shutil.copy(f'{D}/../avatares-r01/svg/{b}{w}.svg', f'{D}/avatares/avatar-{a}{v}.svg')
print('ok')
