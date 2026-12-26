// Prototipo: datos ficticios, no guarda nada. El botón de una tarea la da por hecha; falta diseñar la captura (°Brix, °C…).
const $=s=>document.querySelector(s),IC=JSON.parse($('#iconos').textContent),DIB=JSON.parse($('#dibujos').textContent);
const S=p=>`<svg class="i" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${p}</svg>`;
const TONO={error:S('<circle cx="8" cy="8" r="6.5"/><path d="M8 4.8v3.8M8 11.2v.1"/>'),aviso:S('<circle cx="8" cy="8" r="6.5"/><path d="M8 4.500V8l2.3 1.5"/>'),info:S('<path d="M3 8h10M9 4l4 4-4 4"/>'),hecho:S('<path d="m3.5 8.5 3 3 6-7"/>')};
const ORDEN={error:0,aviso:1,info:2};
const ETAPAS=[['Maguey','agave',2],['Horneado','horno',1],['Molienda','molino',1],['Fermentación','tina',4],['Destilación','alambique',1],['Lotes','botella',6]];
let tareas=[
  {n:'Tina 14',d:'Espadín 01 · día 7',e:'Fermentación',t:'error',m:'Atrasada desde ayer',b:'Medir',h:'Medición guardada',v:'Medida'},
  {n:'Tina 17',d:'Ensamble 03 · día 8',e:'Fermentación',t:'aviso',m:'Falta medir hoy',b:'Medir',h:'Medición guardada',v:'Medida'},
  {n:'Molienda 04',d:'Espadín 04 · terminada',e:'Molienda',t:'info',m:'Lista para fermentar',b:'Avanzar',h:'Pasó a fermentación',v:'Pasó a fermentación'}];
let hechas=[['Tina 16','Medida','09:15','Laura M.'],['Tina 15','Medida','08:42','Laura M.'],['Alambique 2','Corte registrado','08:20','Tomás R.'],['Horno 1','Temperatura registrada','07:50','Tomás R.'],['Agave 06','Peso registrado','07:15','Tomás R.']];
// Cuánto baja el disco (en unidades del dibujo) para que el cobre a la vista sea 0, 10, 20… 100 % del total
const BAJA=[42.9,32.5,26.9,22.6,19.0,15.7,12.5,9.4,6.3,3.2,0.0],baja=n=>{const k=Math.min(9,Math.floor(n*10)),r=n*10-k;return BAJA[k]+(BAJA[k+1]-BAJA[k])*r};
let todas=false,cargando=false;const TOPE=5;
const esc=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function pintar(){
  const f=tareas.length,tot=f+hechas.length;tareas.sort((a,b)=>ORDEN[a.t]-ORDEN[b.t]);
  $('h1').textContent=cargando?'Hoy':f?`${f===1?'Falta 1 tarea':`Faltan ${f} tareas`}`:tot?'Todo listo por hoy':'Sin tareas para hoy';
  $('#fecha').textContent=new Intl.DateTimeFormat('es-MX',{weekday:'long',day:'numeric',month:'long'}).format(new Date()).replace(/^./,c=>c.toUpperCase());
  $('#avance').textContent=!cargando&&tot?`${hechas.length} de ${tot} hechas`:'';
  const nivel=cargando||!tot?0:hechas.length/tot,raiz=document.documentElement.style;raiz.setProperty('--nivel',nivel);raiz.setProperty('--baja',baja(nivel));
  $('main').setAttribute('aria-busy',cargando);
  $('#tareas').innerHTML=cargando?'<li class="tarea"><i class="burbuja"></i><div><i class="hueso" style="width:40%"></i><i class="hueso" style="width:75%;margin-top:8px"></i></div></li>'.repeat(3):
    f?(todas?tareas:tareas.slice(0,TOPE)).map((x,i)=>`<li class="tarea"><i class="burbuja">${IC[ETAPAS.find(e=>e[0]===x.e)[1]]}</i><div><h3>${esc(x.n)}</h3><p>${esc(x.d)}</p><p class="motivo" data-tono="${x.t}">${TONO[x.t]}<span>${esc(x.m)}</span></p></div><button type="button" class="boton${i?' boton--segundo':''}" data-i="${i}" aria-label="${x.b} ${esc(x.n)}">${x.b}</button></li>`).join(''):
    `<li class="vacio">${DIB[tot?'listo':'vacio']}<h3>${tot?'No queda nada pendiente':'No hay producción en curso'}</h3><p>${tot?'Lo que falte mañana aparecerá aquí.':'Cuando inicies una, aquí verás qué toca cada día.'}</p><button type="button" class="boton boton--segundo" data-destino="Producción">Ver producción</button></li>`;
  const mas=$('.todas');mas.hidden=cargando||todas||f<=TOPE;mas.textContent=`Ver las ${f} tareas`;
  $('.etapas').innerHTML=ETAPAS.map(([n,i,c])=>{const p=tareas.filter(t=>t.e===n).length;return`<li><a class="etapa" href="#produccion" data-destino="${n}">${IC[i]}<b>${cargando?'·':tot?c:0}</b><span>${n}</span>${p&&!cargando?`<small>${p} por atender</small>`:''}</a></li>`}).join('');
  $('.hechas').hidden=cargando||!hechas.length;$('#cuantas').textContent=`Hecho hoy · ${hechas.length}`;
  $('.hechas ul').innerHTML=hechas.map(([n,q,h,p])=>`<li>${TONO.hecho}<div>${esc(n)} · ${esc(q.toLowerCase())}<small>${h}, ${esc(p)}</small></div></li>`).join('')}
let tn;function nota(t){clearTimeout(tn);$('.nota').textContent=t;tn=setTimeout(()=>$('.nota').textContent='',3500)}
function hacer(i){const x=tareas[i],c=Cargador.abrir({texto:x.b==='Medir'?`Guardando ${x.n}`:`Avanzando ${x.n}`});
  setTimeout(()=>{c.listo(x.h);(function espera(){if(document.querySelector('dialog[open]'))return requestAnimationFrame(espera);
    const li=document.querySelectorAll('.tarea')[i];li.classList.add('se-va');setTimeout(()=>{
      tareas=tareas.filter(t=>t!==x);hechas.unshift([x.n,x.v,new Date().toTimeString().slice(0,5),'Laura M.']);
      pintar();(document.querySelector('.tarea .boton')||$('h1')).focus({preventScroll:true});$('#voz').textContent=`${x.n}: ${x.h}. ${$('h1').textContent}.`},matchMedia('(prefers-reduced-motion:reduce)').matches?0:300)})()},1300)}
document.addEventListener('click',e=>{const b=e.target.closest('[data-i]'),d=e.target.closest('[data-destino],.cuenta');if(b)return hacer(+b.dataset.i);
  if(d){e.preventDefault();if(!d.hasAttribute('aria-current'))nota(`${d.dataset.destino||'Tu cuenta'}: falta diseñar esta pantalla.`)}});
$('.todas').onclick=()=>{todas=true;pintar();document.querySelectorAll('.tarea .boton')[TOPE].focus()};
function avisar(t,b,r){$('.avisos').hidden=false;$('main').classList.add('con-aviso');$('.aviso b').textContent=t;$('.aviso span').textContent=b}
// Estados para revisión: #listo, #vacio, #muchas, #largo, #cargando, #red
const h=location.hash.slice(1);
if(h==='listo'){hechas=[...tareas.map(t=>[t.n,t.v,'10:05','Laura M.']),...hechas];tareas=[]}
if(h==='vacio'){tareas=[];hechas=[]}
if(h==='muchas')tareas=[...tareas,...[18,19,20,21,22,23].map(k=>({...tareas[1],n:'Tina '+k}))];
if(h==='largo')tareas=tareas.map((t,i)=>i?t:{...t,n:'Tina 14 del palenque de San Baltazar',d:'Ensamble de Espadín, Tobalá y Tepeztate · día 21'});
if(h==='cargando')cargando=true;
if(h==='red')avisar('Sin señal','Ves lo último que se cargó, hoy a las 09:20.');
pintar();
