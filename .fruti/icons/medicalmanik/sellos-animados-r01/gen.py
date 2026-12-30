# Sellos en movimiento · python3 gen.py → propuesta.html (usa ../final/svg y mueve.js)
import json
A=[('expediente','Expediente','La carpeta se cierra y se abre'),('agenda','Agenda','Los aros se levantan y encajan, uno y luego el otro'),('compras','Suscripciones y facturación','El carrito toma vuelo y vuelve'),('farmacia','Farmacia','El frasco se destapa y se tapa'),('impulsa','Impulsa','El megáfono emite dos ondas'),('grupos','Grupos','El equipo se separa y se junta'),('dental','Dental','El diente se dibuja'),('administracion','Administración','El engrane da un cuarto de vuelta')]
D={k:open(f'../final/svg/{k}.svg').read() for k,_,_ in A}
open('propuesta.html','w').write(open('plantilla.html').read().replace('/*DATOS*/',f'const A={json.dumps(A,ensure_ascii=False)},D={json.dumps(D,ensure_ascii=False)};\n'+open('mueve.js').read()))
