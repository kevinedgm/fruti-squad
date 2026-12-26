// Prototipo: el PIN correcto es 2024. No guarda ni envía nada. «Olvidé mi PIN» salta la contraseña y lleva a crear otro.
const $=s=>document.querySelector(s),app=$('.pin'),msg=$('.mensaje'),teclas=$('.teclas'),salidas=$('.salidas'),usar=$('#usar'),voz=$('#voz'),casillas=[...document.querySelectorAll('.casillas i')];
const LARGO=casillas.length,INTENTOS=5;
let nombre='Laura',pin='2024',paso='abrir',escrito='',primero='',quedan=INTENTOS,ocupado=false;
const PASOS={
  abrir:()=>[`Hola, ${nombre}`,'Escribe tu PIN para abrir.',[['Olvidé mi PIN',()=>ir('crear')],[`No soy ${nombre.split(' ')[0]}`,()=>decir('En la app, aquí se abre la entrada con correo y contraseña.')]]],
  crear:()=>['Crea tu PIN',`${LARGO} números para abrir la app en este celular.`,[['Ahora no',()=>abrir()]]],
  confirmar:()=>['Escríbelo otra vez','Para confirmar que es el mismo.',[['Volver a empezar',()=>ir('crear')]]],
  bloqueado:()=>[`Hola, ${nombre}`,'',[[`No soy ${nombre.split(' ')[0]}`,()=>decir('En la app, aquí se abre la entrada con correo y contraseña.')]]]};
function decir(t,error){msg.dataset.tono=error?'error':'';msg.querySelector('span').textContent=t}
function pintar(){casillas.forEach((c,i)=>c.classList.toggle('llena',i<escrito.length));app.style.setProperty('--nivel',escrito.length/LARGO)}
function ir(p,error){const habia=app.contains(document.activeElement)&&!teclas.contains(document.activeElement);paso=p;escrito='';if(p==='crear')primero='';const[t,m,s]=PASOS[p]();
  $('h1').textContent=t;decir(error||m,!!error);const b=p==='bloqueado';teclas.hidden=$('.casillas').hidden=b;usar.hidden=!b;
  salidas.replaceChildren(...s.map(([x,f])=>{const e=document.createElement('button');e.type='button';e.className='enlace';e.textContent=x;e.onclick=f;return e}));
  pintar();ocupado=false;if(b)usar.focus();else if(habia)$('h1').focus()}
function fallo(p,texto){app.dataset.estado='mal';navigator.vibrate?.([40,60,40]);ir(p,texto);setTimeout(()=>app.dataset.estado='reposo',340)}
const facil=n=>new Set(n).size===1||'01234567890'.includes(n)||'09876543210'.includes(n);
function abrir(){ocupado=true;quedan=INTENTOS;const c=Cargador.abrir({texto:'Abriendo Producción',fondo:'opaco'});setTimeout(()=>{c.cerrar();ir('abrir')},3200)}
function comprobar(){const n=escrito;
  if(paso==='abrir'){if(n===pin)return abrir();quedan--;return quedan?fallo('abrir',`Ese PIN no es. ${quedan===1?'Te queda 1 intento':`Te quedan ${quedan} intentos`}.`):fallo('bloqueado',`Fallaste ${INTENTOS} veces. Entra con tu contraseña y crea otro PIN.`)}
  if(paso==='crear'){if(facil(n))return fallo('crear','Es fácil de adivinar. Evita repetidos o seguidos, como 1234.');ir('confirmar');primero=n;return}
  if(n!==primero)return fallo('crear','No coinciden. Escribe de nuevo tu PIN.');pin=n;abrir()}
function numero(d){if(ocupado||paso==='bloqueado'||escrito.length>=LARGO)return;if(!escrito&&msg.dataset.tono)decir(PASOS[paso]()[1]);
  escrito+=d;navigator.vibrate?.(8);pintar();voz.textContent=`${escrito.length} de ${LARGO}`;if(escrito.length===LARGO){ocupado=true;setTimeout(comprobar,320)}}
function borrar(){if(ocupado||!escrito)return;escrito=escrito.slice(0,-1);pintar();voz.textContent=`${escrito.length} de ${LARGO}`}
teclas.addEventListener('click',e=>{const t=e.target.closest('.tecla');if(!t)return;t.dataset.n?numero(t.dataset.n):borrar()});
document.addEventListener('keydown',e=>{if(e.ctrlKey||e.metaKey||e.altKey||document.querySelector('dialog[open]'))return;let t;
  if(/^\d$/.test(e.key)){t=$(`[data-n="${e.key}"]`);numero(e.key)}else if(e.key==='Backspace'){e.preventDefault();t=$('.borrar');borrar()}
  if(t){t.classList.add('toque');setTimeout(()=>t.classList.remove('toque'),120)}});
document.addEventListener('paste',e=>{const n=e.clipboardData.getData('text').trim();if(new RegExp(`^\\d{${LARGO}}$`).test(n)&&!ocupado&&paso!=='bloqueado'){escrito='';[...n].forEach(numero)}});
usar.onclick=()=>{quedan=INTENTOS;ir('crear')};
// Estados para revisión: #dos, #tres, #mal, #bloqueado, #crear, #facil, #confirmar, #nocoincide, #largo
const h=location.hash.slice(1);if(h==='largo')nombre='María Guadalupe Concepción';ir('abrir');
if(h==='dos'||h==='tres'){escrito=h==='dos'?'20':'202';pintar()}
if(h==='mal'){quedan=4;ir('abrir','Ese PIN no es. Te quedan 4 intentos.')}
if(h==='bloqueado')ir(h,'Fallaste 5 veces. Entra con tu contraseña y crea otro PIN.');
if(h==='crear')ir(h);if(h==='confirmar'){ir(h);primero='2468'}
if(h==='facil')ir('crear','Es fácil de adivinar. Evita repetidos o seguidos, como 1234.');if(h==='nocoincide')ir('crear','No coinciden. Escribe de nuevo tu PIN.');
