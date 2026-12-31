# INSTRUCCIONES.md → instrucciones.html (conserva el encabezado y los estilos actuales). Uso: python3 pagina.py [md] [salida]; requiere «markdown»
import os,re,sys,markdown
D=os.path.dirname(os.path.abspath(__file__));A=sys.argv[1:]
h=open(D+'/instrucciones.html').read();cab=h[:h.index('<main>')+6]
b=markdown.markdown(open(A[0] if A else D+'/INSTRUCCIONES.md').read(),extensions=['tables','fenced_code','sane_lists'])
b=b.replace('<pre>','<pre tabindex="0">').replace('<table>','<div class="tb" tabindex="0" role="region" aria-label="Tabla"><table>').replace('</table>','</table></div>').replace('<li>[ ] ','<li class="ck">')
open(A[1] if A else D+'/instrucciones.html','w').write(cab+b+'</main></body></html>')
