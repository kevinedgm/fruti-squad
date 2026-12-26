// Prototipo: datos ficticios, no guarda nada. LIMITE y RARO son supuestos por confirmar con quien fermenta.
const DIB=JSON.parse($('#dibujos').textContent),TINA=$('#icono-tina').innerHTML,app=$('.app');
const LIMITE={brix:[0,30],temp:[0,60]},CALIENTE=40,U={brix:'°Brix',temp:'°C'};
const FLECHA=S('<path d="m6 3.5 4.5 4.500L6 12.5"/>');
// historia: [día, °Brix, °C]; los días sin medir no se rellenan
let tinas=[
  {id:14,l:'Espadín 01',dia:7,t:'error',m:'Atrasada: última el día 5',h:[[1,14.2,26],[2,13.6,28],[3,12.7,30],[4,11.6,31],[5,10.5,31]]},
  {id:17,l:'Ensamble 03',dia:8,t:'aviso',m:'Falta medir hoy',h:[[1,13.8,25],[2,13.1,27],[3,12,29],[4,10.7,30],[5,9.4,31],[6,8.2,31],[7,7.1,30]]},
  {id:16,l:'Espadín 02',dia:5,h:[[1,14,25],[2,13.3,27],[3,12.4,29],[4,11.2,30]],hoy:[10.1,30.5],a:'09:15',q:'Laura M.'},
  {id:15,l:'Espadín 01',dia:7,h:[[1,14.3,26],[2,13.5,28],[3,12.4,30],[4,11.1,31],[5,9.9,31],[6,8.7,30]],hoy:[7.6,29.5],a:'08:42',q:'Laura M.'}];
let puesto='',actual=null,corrige=false,visto='',cargando=false;const F={brix:$('#brix'),temp:$('#temp')},borrador={};
const nom=x=>x.n||`Tina ${x.id}`,n1=v=>String(Math.round(v*10)/10),lee=k=>{const s=F[k].value.trim().replace(',','.').replace(/\s/g,'');return s===''?null:/^\d*\.?\d+$|^\d+\.$/.test(s)?+s:NaN};
const faltan=()=>tinas.filter(x=>!x.hoy),ultima=x=>x.h[x.h.length-1],cuando=(x,d)=>d===x.dia-1?'ayer':`día\u00a0${d}`;
const amplio=()=>innerWidth>=1024;

function pintar(){
  const f=faltan(),t=tinas.length,h=tinas.filter(x=>x.hoy);
  $('h1').textContent=cargando?'Medir':!t?'Sin tinas':f.length?(f.length===1?'Falta 1 tina':`Faltan ${f.length} tinas`):'Tinas medidas';
  $('#fecha').textContent=new Intl.DateTimeFormat('es-MX',{weekday:'long',day:'numeric',month:'long'}).format(new Date()).replace(/^./,c=>c.toUpperCase());
  $('#avance').textContent=!cargando&&t?`${h.length} de ${t} medidas`:'';avance(t&&!cargando?h.length/t:0);
  $('main').setAttribute('aria-busy',cargando);app.classList.toggle('solo-vacio',cargando||!t);
  const fila=x=>`<li><button type="button" class="fila${x.hoy?' hecha':''}" data-tina="${x.id}"${actual===x&&amplio()?' aria-current="true"':''}><i class="burbuja">${x.hoy?TONO.hecho:TINA}</i><span><b>${esc(nom(x))}</b>${x.hoy?`<span>${n1(x.hoy[0])} °Brix · ${n1(x.hoy[1])} °C</span><span>${x.a}, ${esc(x.q)}</span>`:`<span>${esc(x.l)} · día ${x.dia}</span><span class="motivo" data-tono="${x.t}">${TONO[x.t]}<span>${esc(x.m)}</span></span>`}</span>${FLECHA}</button></li>`;
  $('#lista').innerHTML=cargando?`<h2>Por medir</h2><ul class="lamina">${'<li class="fila"><i class="burbuja"></i><span><i class="hueso" style="width:40%"></i><i class="hueso" style="width:75%;margin-top:8px"></i></span></li>'.repeat(3)}</ul>`:
    !t?`<div class="lamina vacio">${DIB.vacio}<h3>No hay tinas fermentando</h3><p>Cuando llenes una, aquí la verás para medirla cada día.</p><button type="button" class="boton boton--segundo" data-destino="Producción">Ver producción</button></div>`:
    (f.length?`<h2>Por medir</h2><ul class="lamina">${f.map(fila).join('')}</ul>`:`<div class="lamina vacio">${DIB.listo}<h3>Ya mediste todas las tinas</h3><p>Mañana vuelven a aparecer aquí.</p></div>`)+(h.length?`<h2>Medidas hoy</h2><ul class="lamina">${h.map(fila).join('')}</ul>`:'')}

function abrir(x,foco){clearTimeout(tr);guardaBorrador();actual=x;corrige=false;visto='';app.dataset.vista=x?'toma':'lista';limpia();
  if(!x){pintar();if(foco){(document.querySelector(`[data-tina="${foco}"]`)||$('h1')).focus()}document.title='Medir · ISTMEÑO';return}
  document.title=`${nom(x)} · Medir · ISTMEÑO`;$('#nombre-tina').textContent=nom(x);$('#lote').textContent=`${x.l} · día ${x.dia}`;
  const m=$('#motivo');m.hidden=!!x.hoy;m.dataset.tono=x.t;m.innerHTML=x.hoy?'':TONO[x.t]+`<span>${esc(x.m)}</span>`;
  const b=borrador[x.id];F.brix.value=b?b[0]:'';F.temp.value=b?b[1]:'';pintar();modo();revisa();scrollTo(0,0);
  if(foco)(x.hoy?$('#nombre-tina'):F.brix).focus({preventScroll:true})}
function guardaBorrador(){if(actual&&!$('form').hidden&&!corrige)borrador[actual.id]=F.brix.value||F.temp.value?[F.brix.value,F.temp.value]:null}
function modo(){const x=actual,ver=x.hoy&&!corrige;$('form').hidden=ver;const g=$('.guardada');g.hidden=!ver;$('#guardar').textContent=corrige?'Guardar corrección':'Guardar';
  if(ver){const s=faltan()[0];g.innerHTML=`<div class="guardada__dato"><i class="burbuja">${TONO.hecho}</i><div><b>${n1(x.hoy[0])} °Brix · ${n1(x.hoy[1])} °C</b><span>Hoy ${x.a}, ${esc(x.q)}</span>${cambio(x,x.hoy[0])?`<span>${cambio(x,x.hoy[0])}</span>`:''}</div></div>`+
    (s?`<button type="button" class="boton" data-tina="${s.id}">Medir ${esc(nom(s))}</button>`:`<div class="vacio">${DIB.listo}<h3>Ya mediste todas las tinas</h3><button type="button" class="boton" data-destino="Hoy">Volver a Hoy</button></div>`)+`<button type="button" class="enlace" data-corregir>Corregir esta medición</button>`}
  grafica()}
function cambio(x,v){const u=ultima(x);if(!u)return'';const d=Math.round((v-u[1])*10)/10,c=u[0]===x.dia-1?'desde ayer':`desde el día\u00a0${u[0]}`;return d===0?`Igual que ${u[0]===x.dia-1?'ayer':`el día ${u[0]}`}`:`${d<0?'Bajó':'Subió'} ${n1(Math.abs(d))} ${c}`}

// Tres niveles: imposible (no deja guardar), raro (avisa y deja guardar) y normal (dice cuánto cambió)
function problemas(final){const E={},R=[],x=actual;for(const k of['brix','temp']){const v=lee(k),[a,b]=LIMITE[k];
    if(v===null){if(final)E[k]={t:k==='brix'?'Falta el °Brix.':'Falta la temperatura.'};continue}
    if(Number.isNaN(v)){E[k]={t:'Escribe solo el número, por ejemplo '+(k==='brix'?'8.2':'29')+'.'};continue}
    if(v<a||v>b){const p=v/10;E[k]={t:`${n1(v)} ${U[k]} no es posible en una tina.`,s:p>=(k==='brix'?1:15)&&p<=(k==='brix'?20:45)?n1(p):null}}}
  const b=lee('brix'),t=lee('temp'),u=x&&ultima(x);
  if(!E.brix&&b!==null&&u&&b>u[1])R.push({t:'El azúcar subió',d:`Marcaba ${n1(u[1])} ${u[0]===x.dia-1?'ayer':`el día\u00a0${u[0]}`}. En fermentación suele bajar: revisa la lectura.`});
  if(!E.temp&&t!==null&&t>CALIENTE)R.push({t:'Tina caliente',d:`${n1(t)} °C pasa del máximo de ${CALIENTE} °C.`});
  return{E,R}}
function limpia(){$('#problemas').innerHTML=puesto='';for(const k in F)F[k].removeAttribute('aria-invalid')}
function revisa(final){const{E,R}=problemas(final),x=actual,u=x&&ultima(x);
  for(const k in F)E[k]?F[k].setAttribute('aria-invalid','true'):F[k].removeAttribute('aria-invalid');
  const c=(tono,t,d,s,k)=>`<div class="aviso" data-tono="${tono}">${TONO.error}<div><b>${t}</b>${d?`<span>${d}</span>`:''}${s?`<button type="button" class="enlace" data-usar="${k}:${s}">Usar ${s}</button>`:''}</div></div>`;
  const html=Object.entries(E).map(([k,e])=>c('error',e.t,e.s?`¿Quisiste escribir ${e.s}?`:'',e.s,k)).join('')+R.map(r=>c('aviso',r.t,r.d)).join('');
  if(puesto!==html)$('#problemas').innerHTML=puesto=html;visto=R.map(r=>r.t).join();
  const v=lee('brix'),ok=v!==null&&!E.brix;$('#brix-ref').innerHTML=!u?'Primera medición':ok?`<b>${cambio(x,v)}</b>`:`${cuando(x,u[0]).replace(/^./,c=>c.toUpperCase())}: ${n1(u[1])}`;
  $('#temp-ref').textContent=u?`${cuando(x,u[0]).replace(/^./,c=>c.toUpperCase())}: ${n1(u[2])}`:'Primera medición';
  $('#guardar').textContent=corrige?'Guardar corrección':R.length&&!Object.keys(E).length?'Guardar así':'Guardar';grafica();return{E,R}}

let tr;for(const k in F){F[k].addEventListener('input',()=>{clearTimeout(tr);F[k].removeAttribute('aria-invalid');
    // la gráfica responde al instante; los avisos esperan a que se termine de escribir
    grafica();tr=setTimeout(()=>actual&&revisa(),700)});// al salir del campo se espera un poco: redibujar entre el toque y su fin movería el botón y perdería el toque
  F[k].addEventListener('blur',()=>{clearTimeout(tr);tr=setTimeout(()=>actual&&revisa(),250)})}
F.brix.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();F.temp.focus()}});
$('form').addEventListener('submit',e=>{e.preventDefault();clearTimeout(tr);const antes=visto,{E,R}=revisa(true),k=Object.keys(E)[0];if(k)return F[k].focus();
  // un aviso nuevo se lee antes de guardar: la primera vez se muestra, la segunda guarda
  if(R.length&&antes!==visto){$('#guardar').focus();return}
  const x=actual,v=[lee('brix'),lee('temp')],c=Cargador.abrir({texto:`Guardando ${nom(x)}`});
  setTimeout(()=>{if(RED){c.cerrar();avisar();return}c.listo('Medición guardada');(function espera(){if(document.querySelector('dialog[open]'))return requestAnimationFrame(espera);
    x.hoy=v;x.a=new Date().toTimeString().slice(0,5);x.q='Laura M.';delete borrador[x.id];F.brix.value=F.temp.value='';corrige=false;$('#motivo').hidden=true;pintar();modo();$('#nombre-tina').focus({preventScroll:true});scrollTo(0,0);$('#voz').textContent=`${nom(x)} guardada. ${$('h1').textContent}.`})()},900)});
document.addEventListener('click',e=>{const q=s=>e.target.closest(s),t=q('[data-tina]'),u=q('[data-usar]'),d=q('[data-destino],.cuenta');
  if(t)return abrir(tinas.find(x=>x.id===+t.dataset.tina),true);
  if(u){clearTimeout(tr);const[k,v]=u.dataset.usar.split(':');F[k].value=v;revisa();F[k].focus();return}
  if(q('.volver')){e.preventDefault();return abrir(null,actual.id)}
  if(q('[data-corregir]')){corrige=true;F.brix.value=n1(actual.hoy[0]);F.temp.value=n1(actual.hoy[1]);modo();revisa();F.brix.focus();F.brix.select();return}
  if(q('.medida .caja'))q('.medida .caja').querySelector('input').focus();
  if(d){e.preventDefault();if(!d.hasAttribute('aria-current'))nota(d.dataset.destino==='Hoy'?'Hoy ya está diseñada: abre inicio-istmeno.html.':`${d.dataset.destino||'Tu cuenta'}: falta diseñar esta pantalla.`)}});

// Gráfica: azúcar por día. Una serie, eje desde 0, los días sin medir quedan punteados
let G=null;
function grafica(marca){const x=actual,svg=$('.grafica');if(!x)return;const W=svg.clientWidth||320,H=168,L=26,R=22,T=18,B=24,D=[...x.h.map(([d,b,t])=>({d,b,t}))];
  const v=$('form').hidden?x.hoy[0]:lee('brix'),ok=v!==null&&!Number.isNaN(v)&&v>=0&&v<=LIMITE.brix[1];if(ok)D.push({d:x.dia,b:v,t:$('form').hidden?x.hoy[1]:lee('temp'),hoy:1});
  $('.evolucion').hidden=!x.h.length;if(!x.h.length)return;
  const max=Math.max(15,Math.ceil(Math.max(...D.map(p=>p.b))/5)*5),X=d=>L+(d-1)*(W-L-R)/Math.max(1,x.dia-1),Y=b=>T+(max-b)*(H-T-B)/max;let s='';
  for(let g=0;g<=max;g+=5)s+=`<path class="guia" d="M${L} ${Y(g)}H${W-R+10}"/><text x="${L-8}" y="${Y(g)+4}" text-anchor="end">${g}</text>`;
  const paso=x.dia>14?5:x.dia>9||W<250?2:1;for(let d=1;d<=x.dia;d++)if(d===x.dia||((x.dia-d)%paso===0&&X(x.dia)-X(d)>30))s+=`<text x="${X(d)}" y="${H-4}" text-anchor="middle">${d===x.dia?'hoy':d}</text>`;
  D.forEach((p,i)=>{if(i){const a=D[i-1];s+=`<path class="linea${p.d-a.d>1?' hueco':''}" d="M${X(a.d)} ${Y(a.b)}L${X(p.d)} ${Y(p.b)}"/>`}});
  D.forEach(p=>s+=`<circle class="${p.hoy?'hoy':'punto'}" cx="${X(p.d)}" cy="${Y(p.b)}" r="${p.hoy?7:4.5}"/>`);
  if(!ok){const u=ultima(x);s+=`<circle class="lugar" cx="${X(x.dia)}" cy="${Y(u[1])}" r="7"/>`}
  const q=marca??D.length-1,p=D[q];if(p){s+=`<text class="valor" x="${Math.min(X(p.d),W-14)}" y="${Y(p.b)-13}" text-anchor="middle">${n1(p.b)}</text>`}
  svg.innerHTML=s;G={X,D};$('#lectura').textContent=marca!=null?`${p.hoy?'Hoy':`Día ${p.d}`}: ${n1(p.b)} °Brix${p.t!=null&&!Number.isNaN(p.t)?` · ${n1(p.t)} °C`:''}`:'°Brix por día';
  $('tbody').innerHTML=[...D].reverse().map(p=>`<tr><th scope="row">${p.hoy?'Hoy':`Día ${p.d}`}</th><td>${n1(p.b)}</td><td>${p.t==null||Number.isNaN(p.t)?'–':n1(p.t)}</td></tr>`).join('')}
$('.grafica').addEventListener('pointermove',e=>{if(!G)return;const x=e.clientX-e.currentTarget.getBoundingClientRect().left;let m=0;G.D.forEach((p,i)=>{if(Math.abs(G.X(p.d)-x)<Math.abs(G.X(G.D[m].d)-x))m=i});grafica(m)});
$('.grafica').addEventListener('pointerleave',()=>grafica());
new ResizeObserver(()=>grafica()).observe($('.evolucion'));
let era=amplio();addEventListener('resize',()=>{if(era!==amplio()){era=amplio();if(era&&!actual&&tinas.length&&!cargando)abrir(faltan()[0]||tinas[0]);else pintar()}});
// teclado abierto: se mide el espacio visible real
const vv=window.visualViewport;let alto=innerHeight,ancho=innerWidth;function medirAlto(){if(innerWidth!==ancho){ancho=innerWidth;alto=innerHeight}alto=Math.max(alto,innerHeight);const v=vv?vv.height*vv.scale:innerHeight;document.documentElement.classList.toggle('teclado',innerWidth<1024&&document.activeElement?.tagName==='INPUT'&&v<alto*.75)}
(vv||window).addEventListener('resize',medirAlto);addEventListener('focusin',medirAlto);addEventListener('focusout',()=>setTimeout(medirAlto,50));

let RED=false;function avisar(){$('.avisos').hidden=false;$('.aviso b').textContent='Sin señal';$('.aviso span').textContent='Lo que escribiste sigue aquí. Toca Guardar cuando vuelva.';scrollTo(0,0)}
// Estados para revisión: #abierta, #escrita, #raro, #caliente, #decimal, #falta, #guardada, #corregir, #todas, #vacio, #cargando, #red, #primera, #largo
const h=location.hash.slice(1),esc1=(a,b)=>{F.brix.value=a;F.temp.value=b;revisa()};
if(h==='vacio')tinas=[];if(h==='cargando')cargando=true;
if(h==='todas')tinas.filter(x=>!x.hoy).forEach(x=>{x.hoy=[x.id===14?8.2:6,29];x.a='09:50';x.q='Laura M.'});
if(h==='largo')Object.assign(tinas[0],{n:'Tina 14 del palenque de San Baltazar',l:'Ensamble de Espadín, Tobalá y Tepeztate',dia:21});
if(h==='primera')tinas.unshift({id:19,l:'Espadín 05',dia:1,t:'aviso',m:'Falta medir hoy',h:[]});
if(h==='guardada')Object.assign(tinas[0],{hoy:[8.2,29],a:'09:42',q:'Laura M.'});
const sola=['abierta','escrita','raro','caliente','decimal','falta','guardada','corregir','red','primera','largo'].includes(h);
app.dataset.vista='lista';if(sola)abrir(h==='corregir'?tinas[2]:tinas[0]);else if(amplio()&&tinas.length&&!cargando)abrir(faltan()[0]||tinas[0]);else pintar();
if(h==='escrita')esc1('8.2','29');if(h==='raro')esc1('11.4','29');if(h==='caliente')esc1('8.2','41.5');if(h==='decimal')esc1('82','29');if(h==='falta'){esc1('8.2','');revisa(true)}
if(h==='corregir')$('[data-corregir]').click();if(h==='red'){RED=true;esc1('8.2','29');avisar()}
