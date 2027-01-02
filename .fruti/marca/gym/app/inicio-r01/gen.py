# python3 gen.py → inicio.html. Símbolo y rayas de ../../final/svg
import os,json
os.chdir(os.path.dirname(os.path.abspath(__file__)));L=lambda n:open(f'../../final/svg/{n}.svg').read()
open('inicio.html','w').write(open('plantilla.html').read().replace('{{cuentas}}',json.dumps([L(f'cuenta-{i}') for i in range(1,6)])).replace('{{simbolo}}',L('simbolo')))
