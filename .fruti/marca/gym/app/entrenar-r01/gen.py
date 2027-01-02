# python3 gen.py → app.html. Estilos base de ../inicio-r01/plantilla.html; rayas de ../../final/svg
import os,json
os.chdir(os.path.dirname(os.path.abspath(__file__)));L=lambda n:open(f'../../final/svg/{n}.svg').read()
b=open('../inicio-r01/plantilla.html').read().split('</style>')[0].replace('<title>Serie, inicio</title>','<title>Serie, entrenar</title>')
i=b.index('<meta name="claude:search"');j=b.index('>',i)+1
b=b[:i]+'<meta name="claude:search" content="Prototipo de Serie, una app personal de gym: inicio, ejercicio serie por serie con kilos y repeticiones comparados con la sesión anterior, cardio en minutos y resumen de lo que mejoró.">'+b[j:]
open('app.html','w').write((b+open('cuerpo.html').read()).replace('{{cuentas}}',json.dumps([L(f'cuenta-{k}') for k in range(1,6)])).replace('{{simbolo}}',L('simbolo')))
