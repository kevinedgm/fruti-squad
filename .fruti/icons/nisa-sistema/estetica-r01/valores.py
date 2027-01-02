# Valores aprobados (31 dic 2026). Lo ejecuta ../sistema/build.py sobre T (tokens de NisaLab); aquí se corrige lo que cambió.
t_=lambda f:[{'name':n,'value':v,'usage':u} for n,v,u in f]
usa('bg','Fondo de la página. Gris azulado muy claro: hace que las tarjetas blancas se noten sin bordes fuertes.')
usa('border','Línea de 1 px alrededor de tarjetas y entre renglones. Decorativa.')
usa('border-control','Borde de campos y botones secundarios: 3.3:1 sobre blanco.')
usa('text-muted','Datos secundarios, encabezados de columna, unidades y ayudas. 6.8:1 sobre blanco.')
usa('conforme','Dentro del límite: barras, puntos y palomitas. 5.1:1 sobre blanco.')
usa('conforme-soft','Fondo de la etiqueta «Aprobada».')
usa('fuera','Fuera del límite, borde de campo con error y botón de acción irreversible. 6.6:1 sobre blanco.')
usa('fuera-soft','Fondo de la etiqueta de rechazo o cancelación.')
usa('alerta','Marcadores e íconos de alerta. 5.5:1 sobre blanco.')
usa('alerta-soft','Fondo de la etiqueta «Regresada» y de los avisos.')
T['color']['tokens']+=t_((
 ('surface-soft','#F8FAFD','Tira de firmas y renglón al pasar el cursor.'),
 ('menu-texto','#333C58','Texto de las opciones del menú en reposo.'),
 ('menu-hover','#F1F4FB','Opción del menú al pasar el cursor.'),
 ('franja-subrayado','#8FA6E3','Subrayado de los enlaces de la ruta.'),
 ('pera-hover','#D0E03A','Botón lima del header al pasar el cursor.'),
 ('on-alerta-soft','#6B4B00','Texto de etiqueta sobre «alerta-soft».'),
 ('aviso-texto','#4A3400','Texto corrido sobre «alerta-soft».'),
 ('fuera-texto','#8F1A11','Mensajes de error y texto sobre «fuera-soft».'),
 ('fuera-hover','#8F1A11','Botón rojo al pasar el cursor.'),
 ('peligro-inicio','#5E0F09','Inicio del degradado rojo del header de ventana. Solo si la acción no se puede deshacer.'),('peligro-franja','#9C2017','Final de ese degradado. Blanco encima: 8.0:1.'),
 ('mensaje-exito-tono','#D5EDD9','Diálogo de mensaje de éxito: inicio del tono de fondo.'),('mensaje-exito-texto','#0B4A2A','Título de ese diálogo.'),
 ('mensaje-alerta-tono','#FFF0C2','Diálogo de advertencia: inicio del tono de fondo. El título usa «aviso-texto».'),
 ('mensaje-error-tono','#FDDEDA','Diálogo de error o de acción irreversible: inicio del tono de fondo.'),('mensaje-error-texto','#7A150E','Título de ese diálogo.')))
T['radius']['tokens']=t_((('radius-sm','7px','Etiquetas rectangulares pequeñas.'),('radius-md','10px','Gráficas pequeñas dentro de un panel.'),('radius-lg','12px','Botones, campos, folios y opciones del menú.'),('radius-aviso','14px','Avisos dentro de la página.'),('radius-xl','18px','Tarjetas, tablas, paneles, menús flotantes y placa del ícono.'),('radius-2xl','24px','Menú lateral, header y ventanas.'),('radius-pill','99px','Etiquetas de estado y barras de avance.')))
T['spacing']['tokens']=t_((('space-1','4px','Entre renglones de una misma lista.'),('space-2','8px','Ícono y texto; entre folios.'),('space-3','12px','Entre botones.'),('space-4','16px','Entre tarjetas; márgenes en celular; entre campos.'),('space-5','20px','Relleno vertical de tarjeta.'),('space-6','24px','Relleno horizontal de tarjeta; entre ícono y título del header.'),('space-7','28px','Relleno de ventana y separación entre sus bloques.'),('space-8','32px','Márgenes del header y del contenido en computadora.'),('space-12','48px','Aire al final de la página.')))
T['sizing']['tokens']=t_((('control','44px','Alto mínimo de botones y de todo lo que se toca.'),('control-alto','48px','Alto de campos, del botón junto a un campo y de los botones del header.'),('icono','20px','Ícono de línea en botones y secciones. 22px en módulos del menú y 16px en etiquetas.'),('placa','80px','Placa blanca del header, con ícono de 64px. En celular 60 y 48; en la barra fija 44 y 36.'),('menu-ancho','308px','Menú lateral abierto.'),('menu-plegado','84px','Menú lateral plegado: solo íconos.'),('menu-opcion','48px','Alto de un módulo en el menú. Las secciones, 44px.'),('difuminado','260px','Cuánto baja el azul del header por detrás del contenido. 200px desde 900px de ancho hacia abajo.'),('corte-cajon','900px','A este ancho o menos, el menú es un cajón.'),('corte-hoja','700px','A este ancho o menos, la ventana sube desde abajo como hoja.'),('corte-celular','600px','A este ancho o menos, la ruta muestra un nivel y el botón secundario queda en ícono.')))
T['shadow']['tokens']=t_((('shadow-tarjeta','0 1px 2px rgba(5, 42, 118, 0.05), 0 6px 16px rgba(5, 42, 118, 0.05)','Tarjetas y tablas. Casi no se ve: solo despega el blanco del fondo.'),('shadow-campo','inset 0 1px 1px rgba(20, 27, 51, 0.05)','Campos: se sienten apenas hundidos.'),('shadow-barra','0 6px 20px rgba(5, 42, 118, 0.22)','Barra fija del header.'),('shadow-flota','0 0 0 1px rgba(5, 42, 118, 0.06), 0 2px 6px rgba(5, 42, 118, 0.08), 0 28px 64px -16px rgba(2, 28, 82, 0.38)','Menús flotantes, ayudas y avisos emergentes.'),('shadow-ventana','0 28px 64px -16px rgba(2, 28, 82, 0.45)','Ventanas. El −16px esconde la sombra a los lados y la deja caer abajo.')))
T['motion']['tokens']=t_((('rapido','150ms','Color de fondo al pasar el cursor y encogimiento al presionar (0.98).'),('barra','180ms','Barra fija y opacidad de las ventanas.'),('cajon','200ms','Menú en celular y menús flotantes.'),('ventana','280ms','Entrada de ventanas: suben 16px y crecen de 0.97 a 1.'),('salida','cubic-bezier(0.2, 0.8, 0.2, 1)','Curva de todo lo que entra: arranca rápido y frena suave.')))
e_=lambda n,fs,lh,w,s,u:{'name':n,'fontSize':f'{fs}px','lineHeight':f'{lh}px','fontWeight':w,'sample':s,'usage':u}
P_='"Poppins", system-ui, sans-serif';G_='"Google Sans Code", ui-monospace, monospace'
T['type']={'fonts':[],'families':{'poppins':P_,'codigo':G_},'groups':[
 {'name':'Títulos','family':'poppins','note':'Poppins 600. En azul «primary» sobre blanco; en blanco sobre azul.','styles':[
  e_('titulo-header',34,42,600,'Recepción de muestras','Título de la página. 30/38 desde 1180 px de ancho hacia abajo y 24/30 en celular. Uno por pantalla.'),
  e_('titulo-ventana',26,32,600,'% Alcohol por volumen','Título de ventana. 22/28 si la ventana mide menos de 600 px de ancho y 18/24 al reducirse.'),
  e_('titulo-barra',18,24,600,'Recepción de muestras','Título en la barra fija.'),
  e_('seccion',17,22,600,'Lecturas','Título de bloque dentro de una ventana o formulario.'),
  e_('grupo',16,23,600,'Metanol y alcoholes superiores','Título de un renglón o grupo de una lista.')]},
 {'name':'Interfaz','family':'poppins','note':'Poppins 400, 500 y 600. Nada baja de 14 px y nada va en mayúsculas sostenidas.','styles':[
  e_('descripcion',17,25,400,'Muestras que llegan al laboratorio.','Línea bajo el título del header. 15/22 en celular.'),
  e_('cuerpo',15,24,400,'Agua de pozo, toma en garrafón de 20 L.','Texto general, menú y campos.'),
  e_('etiqueta',15,20,500,'Volumen de muestra','Nombre de un campo.'),
  e_('boton',15,24,600,'Registrar muestra','Botones.'),
  e_('estado',14,20,500,'Por revisar','Etiquetas de estado y encabezados de columna de captura.'),
  e_('ayuda',14,20,400,'De la bitácora BIT-02-01','Datos secundarios y ayudas. Es el tamaño mínimo.')]},
 {'name':'Valores','family':'codigo','note':'Google Sans Code: todas las cifras miden lo mismo y el cero lleva barra. Para lo que se mide, se compara o se copia.','styles':[
  e_('valor-grande',38,46,500,'46.30','El resultado principal de un panel.'),
  e_('folio-grande',28,36,500,'90118','Folio que encabeza una tarjeta.'),
  e_('valor',18,26,500,'131.20','Captura y lectura de mediciones. Alineado a la derecha.'),
  e_('resultado',16,24,600,'263.25','Resultado en una lista, en «primary».'),
  e_('folio',15,24,500,'EJ-0118','Folios, códigos y fechas en tablas.'),
  e_('unidad',14,22,400,'± 2.20 mg/100 mL','Unidad, incertidumbre y límites, en «text-muted».')]}]}
