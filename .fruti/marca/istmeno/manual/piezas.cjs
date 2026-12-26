// Saca el marcado real de cada pieza desde las pantallas ya hechas (fuentes/*.html)
const {chromium}=require('playwright');const F=__dirname+'/../fuentes/';(async()=>{const b=await chromium.launch(),O={};
const q=async(k,f,h,sel,w=390)=>{const p=await b.newPage({viewport:{width:w,height:844}});await p.goto('file://'+F+f+'-istmeno.html#'+h);await p.waitForTimeout(500);O[k]=await p.evaluate(s=>[...document.querySelectorAll(s)].filter(e=>e.checkVisibility()).map(e=>e.outerHTML),sel);await p.close()};
await Promise.all([q('nav','inicio','','.nav'),q('cab','inicio','','.cabecera'),q('tareas','inicio','','.tarea'),q('etapas','inicio','','.etapas'),q('hechas','inicio','','.hechas'),q('vacioI','inicio','vacio','.vacio'),q('listo','inicio','listo','.vacio'),q('carga','inicio','cargando','.lamina'),
q('filas','medir','','.lamina'),q('medidas','medir','escrita','.medidas'),q('raro','medir','raro','.medidas,#problemas'),q('dec','medir','decimal','.medidas,#problemas'),q('evo','medir','escrita','.evolucion'),q('guardada','medir','guardada','.guardada')]);
require('fs').writeFileSync(F+'piezas.json',JSON.stringify(O,null,1));await b.close()})()
