// Prototipo: no envía nada. Clave «mal» = datos incorrectos, «baja» = cuenta desactivada, «red» = sin señal, «falla» = servidor.
const $=s=>document.querySelector(s), app=$('.entrada'), correo=$('#correo'), clave=$('#clave'), aviso=$('.aviso'), boton=$('.boton');
const PERSONA={nombre:'Laura',correo:'laura.m@istmeno.example'};
const AVISOS={
  mal:['error','No pudimos entrar','El correo o la contraseña no coinciden. Escribe otra vez tu contraseña.'],
  baja:['error','Tu cuenta está desactivada','Pide a tu administrador que la active.'],
  red:['aviso','Sin señal','Lo que escribiste sigue aquí. Toca Entrar cuando vuelva.'],
  falla:['aviso','El sistema no respondió','No es tu contraseña. Espera un momento y toca Entrar.']};
let recordada=false;
function falta(campo,texto){const p=$('#'+campo.id+'-falta');p.hidden=!texto;p.querySelector('span').textContent=texto||'';texto?campo.setAttribute('aria-invalid','true'):campo.removeAttribute('aria-invalid')}
function avisar(k){aviso.hidden=!k;if(!k)return;const[t,a,b]=AVISOS[k];aviso.dataset.tono=t;aviso.querySelector('b').textContent=a;aviso.querySelector('span').textContent=b}
function persona(p){recordada=!!p;$('.persona').hidden=!p;$('#campo-correo').hidden=!!p;$('h1').textContent=p?`Hola, ${p.nombre}`:'Entrar';correo.value=p?p.correo:'';if(p){$('.persona span').textContent=p.correo;$('.persona button').textContent=`No soy ${p.nombre.split(' ')[0]}`}}
function estado(e){app.dataset.estado=e;const v=e==='enviando',l=e==='listo';boton.setAttribute('aria-disabled',v||l);[correo,clave].forEach(c=>c.readOnly=v||l);
  boton.querySelector('.gira').hidden=!v;boton.querySelector('.hecho').hidden=!l;boton.querySelector('span').textContent=v?'Entrando…':l?'Listo':'Entrar';$('#voz').textContent=v?'Entrando':l?'Listo. Abriendo Producción':''}
const revisaCorreo=()=>!correo.value.trim()?'Escribe tu correo.':!/^\S+@\S+\.\S+$/.test(correo.value.trim())?'Revisa el correo: debe verse como nombre@empresa.com.':'';
correo.addEventListener('blur',()=>correo.value&&falta(correo,revisaCorreo()));
[correo,clave].forEach(c=>c.addEventListener('input',()=>falta(c,'')));
$('#ver').addEventListener('click',e=>{const m=clave.type==='password';clave.type=m?'text':'password';e.currentTarget.textContent=m?'Ocultar':'Mostrar';e.currentTarget.setAttribute('aria-label',m?'Ocultar contraseña':'Mostrar contraseña')});
$('.persona button').addEventListener('click',()=>{persona(null);clave.value='';avisar();falta(clave,'');correo.focus()});
$('form').addEventListener('submit',e=>{e.preventDefault();if(app.dataset.estado!=='reposo')return;
  const a=recordada?'':revisaCorreo(),b=clave.value?'':'Escribe tu contraseña.';falta(correo,a);falta(clave,b);avisar();
  if(a||b){(a?correo:clave).focus();return}
  estado('enviando');setTimeout(()=>{const k=AVISOS[clave.value]?clave.value:null;
    if(k){estado('reposo');avisar(k);if(k==='mal'||k==='baja')clave.value='';if(k==='mal')clave.focus();return}
    estado('listo');if(!recordada)$('h1').textContent=`Hola, ${PERSONA.nombre}`;clave.type='password'},1800)});
// Teclado: se mide el espacio visible real, sin suponer el alto del teclado.
const vv=window.visualViewport;let alto=innerHeight,ancho=innerWidth;
function medir(){if(innerWidth!==ancho){ancho=innerWidth;alto=innerHeight}alto=Math.max(alto,innerHeight);const h=vv?vv.height*vv.scale:innerHeight;
  const campo=/INPUT/.test(document.activeElement?.tagName||'');document.documentElement.classList.toggle('teclado',innerWidth<1024&&(h<520||(campo&&h<alto*.75)))}
(vv||window).addEventListener('resize',medir);addEventListener('focusin',medir);medir();
// Estados para revisión: entrada.html#recordada, #vacios, #mal, #baja, #red, #falla, #enviando, #listo, #largo
const h=location.hash.slice(1),llena=()=>{correo.value=PERSONA.correo;clave.value='mezcal2024'};
if(h==='recordada')persona(PERSONA);if(h==='largo'){persona({nombre:'María Guadalupe Concepción Santiago',correo:'maria.guadalupe.concepcion.santiago@istmeno.example'})}
if(h==='vacios')$('form').requestSubmit();if(h==='teclado')llena();if(AVISOS[h]){llena();if(h==='mal'||h==='baja')clave.value='';avisar(h)}
if(h==='enviando'){llena();estado(h)}if(h==='listo'){llena();$('h1').textContent=`Hola, ${PERSONA.nombre}`;estado(h)}
