const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const ico=(n,c='ico')=>`<svg class="${c}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${I[n]||''}</svg>`;
const EI={exito:'ok',aviso:'warn',info:'clock',error:'x'};
let app='expediente',quien='laura',act=null,riel=false,lugar=0,modo='normal',leidos={};
const sh=$('#sh'),marco=$('#marco'),dice=t=>$('#dice').textContent=t;
const cnt=n=>n?`<span class="sh-cnt${riel?' pt':''}" aria-label="${n} pendientes">${n}</span>`:'';
function menu(a){return a.nav.map(([i,t,n,sub],k)=>{const tip=`<span class="sh-tip" aria-hidden="true">${t}</span>`;
 if(!sub.length)return `<li><a href="#" class="sh-it" data-m="${t}"${act[0]===t?' aria-current="page"':''}>${ico(i)}<span class="sh-tx">${t}</span>${cnt(n)}${tip}</a></li>`;
 const ab=act[0]===t,p=sub.reduce((s,x)=>s+x[1],0);
 return `<li><button type="button" class="sh-it${ab?' padre':''}" aria-expanded="${ab&&!riel}" data-g="${k}" aria-label="${t}">${ico(i)}<span class="sh-tx">${t}</span>${ab&&!riel?'':cnt(p)}${ico('chev','ico sh-ch')}${tip}</button><ul class="sh-sub" id="sm-${k}"${ab?'':' hidden'}>${subs(t,sub)}</ul></li>`}).join('')}
const subs=(t,sub)=>sub.map(([s,c])=>`<li><a href="#" class="sh-it" data-m="${t}" data-s="${s}"${act[0]===t&&act[1]===s?' aria-current="page"':''}><span class="sh-tx">${s}</span>${c?`<span class="sh-cnt" aria-label="${c} pendientes">${c}</span>`:''}</a></li>`).join('');
const busca=(a,c)=>a.busca?`<div class="${c}"><button type="button" class="bus in" data-busca aria-haspopup="dialog">${ico('search')}<span>${a.busca}</span><kbd aria-hidden="true">Ctrl K</kbd></button></div>`:'';
const CONALERGIA=['expediente','farmacia','dental'];
const franja=l=>l===null?`<div class="al fal">${ico('warn')}<span>Alergias sin registrar</span></div>`:l.length?`<div class="al si">${ico('stop')}<span>${l.length>1?'Alergias':'Alergia'}: ${l.join(', ')}</span></div>`:`<div class="al no">${ico('ok')}<span>Sin alergias conocidas</span></div>`;
function ficha(n){const p=PC[n];return `${franja(p.al)}<div class="fic"><p>${p.d}</p>${p.al===null?'<button type="button" class="btn b2" data-dice="Registrar alergias">Registrar alergias</button>':''}
 <h4>Últimos signos vitales</h4><dl class="sig">${p.s.map(([t,v,m])=>`<div><dt>${t}</dt><dd>${v} <small>${m}</small></dd></div>`).join('')}</dl><h4>Última consulta</h4><p>${p.c}</p></div>`}
function contenido(a,tit,propia){
 const pie=a.n+(app==='compras'||app==='administracion'?'':' Manik');
 const est=([e,t])=>`<span class="sh-est" style="background:var(--${e}-soft);color:var(--on-${e}-soft)">${ico(EI[e])}${t}</span>`;
 let caja;
 if(modo==='carga')caja=`<div role="status" aria-label="Cargando ${tit}">${ESQ}</div>`;
 else if(modo==='vacio')caja=`<div class="vac">${ico(a.nav.find(x=>x[0]&&x[1]===act[0])[0])}<h2>Todavía no hay nada aquí</h2><p>Cuando haya registros en «${tit}», aparecerán en esta lista.</p>${propia?`<button type="button" class="btn b2" data-cta>${a.cta}</button>`:''}</div>`;
 else if(PC[act[1]])caja=ficha(act[1]);
 else if(!propia)caja=`<div class="vac">${ico(a.nav.find(x=>x[1]===act[0])[0])}<h2>Aquí va «${tit}»</h2><p>Cada app pone su contenido. La barra, el menú y el pie no cambian.</p>${app==='farmacia'&&tit==='Entradas'?`<button type="button" class="btn b2" data-entrada>${ico('plus')}<span>Registrar entrada</span></button>`:''}</div>`;
 else caja=`<table><thead><tr>${a.cols.map(c=>`<th scope="col">${c}</th>`).join('')}<th scope="col"><span class="oculto">Acciones</span></th></tr></thead><tbody>${a.filas.map((f,n)=>`<tr><td>${CONALERGIA.includes(app)?`<button type="button" class="lnk" data-pac="${f[0]}">${f[0]}</button>`:f[0]}</td><td>${f[1]}</td><td class="num">${f[2]}</td><td>${est(f[3])}</td><td class="acc"><button type="button" class="ibtn" data-fila="${n}" aria-haspopup="menu" aria-expanded="false" aria-label="Acciones de ${f[0]}">${ico('mas')}</button></td></tr>`).join('')}</tbody></table>`;
 return `<div class="sh-main">${modo==='corte'?`<div class="corte" role="status">${ico('warn')}<span>Sin conexión. Lo que ves puede no estar al día.</span><button type="button" class="btn c b2" id="reint">Reintentar</button></div>`:''}
 <div class="sh-pag" id="contenido" tabindex="-1" role="region" aria-label="Contenido">${act[1]?`<nav class="sh-migas" aria-label="Ubicación"><span>${act[0]}</span>${ico('chevr')}<span aria-current="page">${act[1]}</span></nav>`:''}
 <div class="sh-cab"><div><h3 class="t" style="font:600 24px/32px var(--font-display);letter-spacing:-.01em">${tit}</h3>${propia&&modo!=='carga'&&modo!=='vacio'?`<p>${a.sub}</p>`:''}</div>${propia?`<div class="fila"><button type="button" class="btn b2" data-baja="Lista exportada">${ico('download')}<span>Exportar</span></button><button type="button" class="btn b1" data-cta>${ico('plus')}<span>${a.cta}</span></button></div>`:''}</div>
 ${busca(a,'sh-bus2')}<section class="sh-trab" aria-label="${tit}">${caja}</section></div>
 <div class="sh-foot"><span>${pie} 4.2</span><span class="sh-ok${modo==='corte'?' no':''}"><i aria-hidden="true"></i>${modo==='corte'?'Sin conexión':'Sistema en línea'}</span><span class="sp"></span><a href="#" data-dice="Aviso de privacidad">Aviso de privacidad</a><a href="#" data-dice="Ayuda y soporte">Ayuda y soporte</a></div></div>`}
function render(foco){
 const a=A[app],peq=a.nav.length<4,q=Q[quien];act=act||a.activo;const tit=act[1]||act[0],propia=tit===a.activo[a.activo.length-1],sin=leidos[app]?0:a.avisos.length;
 sh.className='sh'+(peq?' pequena':'')+(riel&&!peq?' riel':'');
 sh.innerHTML=`<a class="sh-salto" href="#contenido">Saltar al contenido</a>
 <div class="sh-nav" role="banner">${peq?'':`<button type="button" class="ibtn sh-menu" id="bmenu" aria-label="Abrir menú" aria-expanded="false" aria-controls="side">${ico('menu')}</button>`}${B[app]}${busca(a,'sh-bus')}
 <div class="sh-der"><button type="button" class="ibtn sh-ib" id="bavi" aria-label="Avisos${sin?`, ${sin} sin leer`:''}" aria-expanded="false">${ico('bell')}${sin?`<span class="sh-badge" aria-hidden="true">${sin}</span>`:''}</button><button type="button" class="ibtn ba-apps" id="bapps" aria-label="Todas las aplicaciones" aria-expanded="false">${CU}</button>${q.pill}</div></div>
 ${peq?`<nav class="sh-tabs" aria-label="${a.n}"><ul>${a.nav.map(([i,t])=>`<li><a href="#" class="sh-tab" data-m="${t}"${act[0]===t?' aria-current="page"':''}>${ico(i)}${t}</a></li>`).join('')}</ul></nav>`
 :`<div class="sh-side" id="side"><div class="sh-cajon-x"><span class="m"><img src="${SE[app]}" alt="">${a.n}</span><button type="button" class="ibtn" id="bcerrar" aria-label="Cerrar menú">${ico('x')}</button></div>
 ${a.lugares.length>1?`<div class="sh-lugar"><button type="button" id="blug" aria-expanded="false" aria-label="Consultorio: ${a.lugares[lugar]}. Cambiar">${ico('building')}<span class="n"><small>Consultorio</small>${a.lugares[lugar]}</span>${ico('chev','ico fl')}<span class="sh-tip" aria-hidden="true">${a.lugares[lugar]}</span></button></div>`:''}
 <nav class="sh-lista" aria-label="${a.n}"><ul>${menu(a)}</ul></nav><div class="sh-pie-side"><a href="#" class="sh-it" data-dice="Ayuda">${ico('help')}<span class="sh-tx">Ayuda</span><span class="sh-tip" aria-hidden="true">Ayuda</span></a><button type="button" class="sh-it sh-plegar" id="bpleg">${ico(riel?'panel-r':'panel-l')}<span class="sh-tx">${riel?'Desplegar menú':'Plegar menú'}</span>${riel?'<span class="sh-tip" aria-hidden="true">Desplegar menú</span>':''}</button></div></div>`}
 ${contenido(a,tit,propia)}<div class="sh-velo" id="velo" hidden></div>`;
 if(modo==='abre')telon(app);if(foco)$(foco)?.focus({preventScroll:true})}
/* un solo mecanismo para todo lo que flota */
let pan=null,dueno=null;
function cierra(foco){if(!pan)return;pan.remove();pan=null;if(dueno?.isConnected){dueno.setAttribute('aria-expanded','false');if(foco)dueno.focus()}}
function abre(b,html,nombre,lado){const mismo=dueno===b&&pan;cierra();if(mismo)return;dueno=b;pan=document.createElement('div');pan.className='pan '+(lado?'lado':'der');pan.setAttribute('role','group');pan.setAttribute('aria-label',nombre);pan.innerHTML=html;if(!lado){const h=$('.sh-nav').offsetHeight;pan.style.top=h-6+'px';pan.style.maxHeight=`calc(100% - ${h+8}px)`}
 if(lado){const r=b.getBoundingClientRect(),s=sh.getBoundingClientRect(),abajo=lado==='abajo';pan.style.left=(abajo?r.left-s.left:r.right-s.left+10)+'px';pan.style.top=(abajo?r.bottom-s.top+6:r.top-s.top)+'px';if(abajo&&!esRiel())pan.style.width=r.width+'px'}
 sh.append(pan);b.setAttribute('aria-expanded','true');$('a,button',pan)?.focus({preventScroll:true})}
const esRiel=()=>riel&&marco.clientWidth>=1024;
const P={
 apps(){const v=Q[quien].apps.includes(app)?Q[quien].apps:[...Q[quien].apps,app];return `<a class="casa" href="#" data-dice="Inicio de MedicalManik"><img src="${SE.medicalmanik}" alt=""><span><img src="${PAL}" alt="MedicalManik">Inicio y cuenta</span></a><ul class="losas">${v.map(k=>`<li><a href="#" data-ir="${k}"${k===app?' aria-current="page"':''}><img src="${SE[k]}" alt="">${A[k].n}</a></li>`).join('')}</ul>`},
 avisos(){const l=leidos[app];return `<div class="h"><h2>Avisos</h2>${l?'':'<button type="button" class="btn c b3" id="bleer">Marcar como leídos</button>'}</div><ul>${A[app].avisos.map(([i,t,h])=>`<li><a href="#" class="op2${l?'':' nuevo'}" data-dice="${t}">${ico(i)}<span><b>${t}</b><small>${l?'':'Sin leer · '}${h}</small></span></a></li>`).join('')}</ul>`},
 yo(){const q=Q[quien];return `<div class="yo"><img src="${q.av}" alt=""><span><b>${q.n}</b><span>${q.rol}</span></span></div><hr><ul>${[['yo','Mi cuenta'],...(q.perfil?[['store','Mi perfil en el directorio']]:[]),['gear','Preferencias']].map(([i,t])=>`<li><a href="#" class="op2" data-dice="${t}">${ico(i)}<span>${t}</span></a></li>`).join('')}</ul><hr><button type="button" class="op2" data-dice="Cerrar sesión">${ico('salir')}<span>Cerrar sesión</span></button>`},
 lugar(){return `<ul>${A[app].lugares.map((l,i)=>`<li><button type="button" class="op2" data-lug="${i}"${i===lugar?' aria-current="true"':''}><span>${l}</span>${i===lugar?ico('ok'):''}</button></li>`).join('')}</ul>`}};
function cajon(si){cierra();sh.classList.toggle('cajon',si);$('#velo').hidden=!si;$('.sh-nav').inert=$('.sh-main').inert=si;$('#bmenu').setAttribute('aria-expanded',si);$(si?'#bcerrar':'#bmenu').focus()}
sh.addEventListener('click',e=>{const b=e.target.closest('a,button');if(!b){if(e.target.id==='velo')cajon(false);return}if(b.tagName==='A')e.preventDefault();const d=b.dataset;if(flotaClic(b,d))return;
 if(b.classList.contains('sh-salto'))$('#contenido').focus();
 else if(b.classList.contains('ba-casa')){cierra();dice('El sello y MedicalManik llevan al inicio de MedicalManik.')}
 else if(d.dice){cierra(true);dice(`En la app real, esto abre «${d.dice}».`)}
 else if(d.pac)verPaciente(d.pac)
 else if(d.ir){cierra();abreApp(d.ir)}
 else if(d.lug){lugar=+d.lug;const c=sh.classList.contains('cajon');cierra();render();if(c)cajon(true);$('#blug').focus();dice(`Ahora ves los datos de ${A[app].lugares[lugar]}.`)}
 else if(d.m){cierra();irSeccion(d.s?[d.m,d.s]:[d.m])}
 else if(d.g){const g=A[app].nav[d.g];if(esRiel())abre(b,`<h2>${g[1]}</h2><ul>${subs(g[1],g[3]).replaceAll('sh-it','op2')}</ul>`,g[1],'lado');else{const u=b.nextElementSibling,ab=u.hidden;u.hidden=!ab;b.setAttribute('aria-expanded',ab)}}
 else if(b.id==='bavi')abre(b,P.avisos(),'Avisos');else if(b.id==='bapps')abre(b,P.apps(),'Todas las aplicaciones');else if(b.classList.contains('ba-pill'))abre(b,P.yo(),'Tu cuenta');else if(b.id==='blug')abre(b,P.lugar(),'Elegir consultorio','abajo');
 else if(b.id==='bleer'){leidos[app]=1;cierra();render('#bavi')}
 else if(b.id==='bpleg'){cierra();riel=!riel;render('#bpleg')}
 else if(b.id==='bmenu')cajon(true);else if(b.id==='bcerrar')cajon(false);
 else if(b.id==='reint')ocupa(b,'Reintentando…',()=>{elige($('[data-modo=normal]'));$('#contenido').focus({preventScroll:true});avisa('Volvió la conexión')})});
document.addEventListener('click',e=>{if(pan&&!sh.contains(e.target))cierra();else if(pan&&!pan.contains(e.target)&&!dueno.contains(e.target))cierra()},true);
document.addEventListener('keydown',e=>{if(e.key!=='Escape')return;if(pila.length)ovCierra();else if(pan)cierra(true);else if(sh.classList.contains('cajon'))cajon(false)});
function irA(k,propio){turno++;$('#cop').textContent='';app=k;act=null;if(propio)quien=A[k].quien;lugar=0;$$('[data-app]').forEach(x=>{const s=x.dataset.app===k;x.setAttribute('aria-checked',s);x.tabIndex=s?0:-1});dice('');render(propio?null:'#contenido')}
function elige(b){ovFuera();$$('[role=radio]',b.closest('[role=radiogroup]')).forEach(x=>{x.setAttribute('aria-checked',x===b);x.tabIndex=x===b?0:-1});const d=b.dataset;cierra();if(d.app)irA(d.app,true);if(d.ancho){marco.dataset.ancho=d.ancho;render()}if(d.modo){modo=d.modo;render()}}
$$('[role=radiogroup]').forEach(g=>{const bs=$$('[role=radio]',g);bs.forEach((b,i)=>{b.onclick=()=>elige(b);b.onkeydown=e=>{const d={ArrowRight:1,ArrowDown:1,ArrowLeft:-1,ArrowUp:-1}[e.key];if(d){e.preventDefault();const n=bs[(i+d+bs.length)%bs.length];elige(n);n.focus()}}})});
