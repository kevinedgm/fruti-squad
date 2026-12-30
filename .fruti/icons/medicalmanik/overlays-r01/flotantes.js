const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],quieto=()=>matchMedia('(prefers-reduced-motion:reduce)').matches,espera=t=>new Promise(r=>setTimeout(r,t));
let tc;function avisa(t){const a=document.createElement('div');a.className='avb';a.innerHTML=IC.ok;const x=document.createElement('span');x.textContent=t;a.append(x);$('#cop').replaceChildren(a);clearTimeout(tc);tc=setTimeout(()=>$('#cop').textContent='',6000)}
/* overlays */
const dueno=new Map();
function abre(id,de){const d=$('#'+id);if(d.open)return;dueno.set(d,de||document.activeElement);d.dataset.ini=valores(d);d.classList.remove('sale');d.style.transform='';if(id==='datos'&&innerWidth>=640){d.show();$('input',d).focus()}else{d.showModal();if(!$('[autofocus]',d))$('.ov-b input,.pal-c input',d)?.focus()}if(id==='pal'){$('#palq').value='';filtra()}}
const valores=d=>$$('input',d).map(i=>i.value).join('|'),sucio=d=>d.id!=='pal'&&d.dataset.ini!==valores(d);
async function cierra(d,forzar){if(!d.open||d.classList.contains('sale'))return;if(!forzar&&sucio(d)){pend=d;abre('desc',document.activeElement);return}d.classList.add('sale');if(!quieto())await espera(150);d.close();d.classList.remove('sale');const o=dueno.get(d);if(o?.isConnected)o.focus({preventScroll:true})}
let pend=null;$('#sides').onclick=async()=>{const p=pend;await cierra($('#desc'),true);$$('input',p).forEach(i=>i.value=i.defaultValue);cierra(p,true)};
document.addEventListener('click',e=>{const a=e.target.closest('[data-abre]'),c=e.target.closest('[data-cierra]'),g=e.target.closest('[data-guarda]'),h=e.target.closest('[data-hecho]');
 if(a){const m=a.closest('#mn');if(m)m.hidePopover();abre(a.dataset.abre,m?$('#bmn'):a)}else if(c)cierra(c.closest('dialog'));else if(g)guarda(g);else if(h){$('#mn').hidePopover();$('#bmn').focus();avisa(h.dataset.hecho)}});
async function guarda(b){if(b.getAttribute('aria-busy'))return;const s=$('span',b),t=s.textContent,w=b.offsetWidth;b.setAttribute('aria-busy','true');b.style.minWidth=w+'px';const o=document.createElement('span');o.className='aro';b.prepend(o);s.textContent=b.classList.contains('b5')?'Eliminando…':'Guardando…';await espera(1100);o.remove();s.textContent=t;b.removeAttribute('aria-busy');const d=b.closest('dialog');if(!d.open||!d.isConnected)return;$$('input',d).forEach(i=>i.defaultValue=i.value);await cierra(d,true);avisa(b.dataset.guarda)}
document.addEventListener('keydown',e=>{if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'){e.preventDefault();if(!$('dialog:modal')&&$('#pal')&&$('#demo').hidden)abre('pal')}else if(e.key==='Escape'){const l=$('#datos');if(l.open&&!$('dialog:modal')&&!$('#mn')?.matches(':popover-open')){e.preventDefault();cierra(l)}$$('.es>.tip').forEach(t=>t.classList.add('callada'))}});
/* buscador */
let vis=[],sel=0;const norm=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
function filtra(){const q=norm($('#palq').value.trim());vis=OPC.filter(o=>norm(o[2]+' '+o[3]).includes(q));sel=0;pinta();$('#palv').hidden=!!vis.length;$('#palv').textContent=vis.length?'':`No hay nada con «${$('#palq').value.trim()}». Prueba con el nombre o la clave del expediente.`}
function pinta(){let g='',h='';vis.forEach((o,n)=>{if(o[0]!==g){h+=(g?'</div>':'')+`<div role="group" aria-label="${o[0]}"><h3 aria-hidden="true">${o[0]}</h3>`;g=o[0]}h+=`<div class="pal-o" role="option" id="po${n}" data-n="${n}" aria-selected="${n===sel}">${IC[o[1]]}<span>${o[2]}</span>${o[3]?`<small>${o[3]}</small>`:''}</div>`});$('#pall').innerHTML=h+(g?'</div>':'');$('#pall').hidden=!vis.length;const q=$('#palq');vis.length?q.setAttribute('aria-activedescendant','po'+sel):q.removeAttribute('aria-activedescendant');$('#po'+sel)?.scrollIntoView({block:'nearest'})}
async function elige(){const o=vis[sel];if(!o)return;await cierra($('#pal'),true);avisa(`Abriría «${o[2]}»`)}
/* menú */
/* loaders */
const enlaza=d=>{d.addEventListener('cancel',e=>{e.preventDefault();cierra(d)});d.addEventListener('mousedown',e=>{d._f=e.target===d});d.addEventListener('click',e=>{if(e.target===d&&d._f&&['borra','pal'].includes(d.id)){const r=d.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)cierra(d)}});
 const a=$('.asa',d);if(a){let y=null;a.onpointerdown=e=>{y=e.clientY;a.setPointerCapture(e.pointerId)};a.onpointermove=e=>{if(y!==null)d.style.transform=`translateY(${Math.max(0,e.clientY-y)}px)`};a.onpointerup=a.onpointercancel=e=>{if(y===null)return;const m=e.clientY-y;y=null;d.style.transform='';if(m>90&&e.type==='pointerup')cierra(d)}}};
let sub=0;const barra=(p,t)=>{const s=$('#sub');$('.avz-p i',s).style.setProperty('--p',p+'%');$('.avz-p',s).setAttribute('aria-valuenow',Math.round(p));$('small',s).textContent=t};
const fin=()=>{const f=document.activeElement===$('#bcan');$('#bsub').hidden=false;$('#bcan').hidden=true;if(f)$('#bsub').focus()};
addEventListener('scroll',()=>{const mn=$('#mn');mn.matches(':popover-open')&&Math.abs(scrollY-mn._y)>24&&mn.hidePopover()},{passive:true});
/* todo lo que cambia con la app */
function monta(){$$('#cont dialog').forEach(enlaza);
$$('.tip').forEach(t=>['mouseleave','focusout'].forEach(v=>t.addEventListener(v,()=>t.classList.remove('callada'))));
if($('#pal')){$('#palq').oninput=filtra;$('#palq').onkeydown=e=>{const d={ArrowDown:1,ArrowUp:-1}[e.key];if(d&&vis.length){e.preventDefault();sel=(sel+d+vis.length)%vis.length;pinta()}else if(e.key==='Enter'){e.preventDefault();elige()}};
$('#pall').onclick=e=>{const o=e.target.closest('.pal-o');if(o){sel=+o.dataset.n;elige()}};
}
const mn=$('#mn'),bmn=$('#bmn'),ops=$$('[role=menuitem]',mn);
bmn.onclick=()=>{if(mn._c&&Date.now()-mn._c<200)return;mn.showPopover();const r=bmn.getBoundingClientRect(),h=mn.offsetHeight,w=mn.offsetWidth;mn.style.left=Math.max(8,Math.min(r.left,innerWidth-w-8))+'px';mn.style.top=(r.bottom+h+14>innerHeight?r.top-h-6:r.bottom+6)+'px';mn._y=scrollY;ops[0].focus({preventScroll:true})};
mn.addEventListener('toggle',e=>{bmn.setAttribute('aria-expanded',e.newState==='open');if(e.newState==='closed')mn._c=Date.now()});
mn.onkeydown=e=>{const i=ops.indexOf(document.activeElement),n={ArrowDown:i+1,ArrowUp:i-1,Home:0,End:ops.length-1}[e.key];if(n!==undefined){e.preventDefault();ops[(n+ops.length)%ops.length].focus()}else if(e.key==='Tab')mn.hidePopover()};
$('#rep').onclick=()=>{const c=$('#apc'),n=c.cloneNode(true);c.replaceWith(n)};
$('#pau').onclick=e=>{const b=e.currentTarget,p=b.getAttribute('aria-pressed')!=='true';b.setAttribute('aria-pressed',p);$('span',b).textContent=p?'Reanudar movimiento':'Pausar movimiento';$('#lo').classList.toggle('quieto',p)};
$('#bsub').onclick=async()=>{const k=++sub,s=$('#sub'),i=$('.avz-i',s);i.className='avz-i';i.innerHTML=IC.file;$('#bcan').hidden=false;$('#bsub').hidden=true;$('#bcan').focus();for(let p=0;p<100;p+=5){if(k!==sub)return;barra(p,`${p} %, faltan unos ${Math.max(1,Math.ceil((100-p)/25))} segundos`);await espera(180)}if(k!==sub)return;barra(100,'Listo, 2.4 MB');i.classList.add('ok');i.innerHTML=IC.ok;fin();avisa('Estudio guardado')};
$('#bcan').onclick=()=>{sub++;barra(0,'Cancelado. No se guardó nada');fin()};
$('#todo').onclick=async()=>{const d=$('#demo'),b=$('#todo'),m=$('main');if(!d.hidden)return;d.replaceChildren($('#tape').content.cloneNode(true));d.hidden=false;m.inert=true;await espera(1700);const f=$('#act .dat').innerHTML;d.innerHTML=`<div class="pg" style="gap:20px"><h2>${NOM[cual][1]}</h2><div class="hj" id="dh">${ESQ}</div></div>`;await espera(1600);$('#dh').innerHTML=`<div class="lista">${f}</div>`;await espera(1500);d.hidden=true;m.inert=false;b.focus({preventScroll:true});avisa('Así se ve una carga completa')};
}
enlaza($('#desc'));monta();
const repite=n=>n.replaceWith(n.cloneNode(true));$('#rep8').onclick=()=>$$('#oc>div').forEach(repite);
async function cambia(k){const d=$('#datos');if(d.open){if(sucio(d)){$('#sapp').value=cual;cierra(d);return}await cierra(d,true)}sub++;cual=k;OPC=OPS[k];$('#cont').replaceChildren($('#t-'+k).content.cloneNode(true));monta();$('#nom').textContent=NOM[k][0];$('#sapp').value=k;$$('[data-app]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.app===k));$('#demo').setAttribute('aria-label','Abriendo '+NOM[k][0])}
$$('[data-app]').forEach(b=>b.onclick=()=>cambia(b.dataset.app));$('#sapp').onchange=e=>cambia(e.target.value);
