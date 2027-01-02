/* ===== Guardado en la cuenta de Claude =====
   Cada pieza es un documento privado de la persona: base (plan, rutinas, ejercicios), cuerpo (peso y grasa) y uno por entreno.
   env = lo último que sabemos que tiene la cuenta. Lo que difiere de env falta por enviar. */
const canon=x=>Array.isArray(x)?x.map(canon):x&&typeof x=='object'?Object.fromEntries(Object.keys(x).sort().map(k=>[k,canon(x[k])])):x,J=x=>x===undefined?undefined:JSON.stringify(canon(x)),L=x=>x===undefined?undefined:JSON.parse(x);
const parte=d=>({base:J({v:1,plan:d.plan,rut:d.rut,dias:d.dias,cat:d.cat,copia:d.copia}),cuerpo:J({peso:d.peso,grasa:Object.fromEntries(d.grasa.map(g=>[g.f,[g.v,g.m]]))}),...Object.fromEntries(d.ses.map(s=>['s'+s.id,J(s)]))});
const junta=p=>{const b=L(p.base)||vacia(),c=L(p.cuerpo)||{peso:{},grasa:{}};return{...b,peso:c.peso,grasa:Object.entries(c.grasa).map(([f,[v,m]])=>({f,v,m})),ses:Object.keys(p).filter(k=>/^s\d+$/.test(k)&&p[k]!==undefined).map(k=>L(p[k]))}};
const VAC=parte(vacia()),esO=x=>x&&typeof x=='object'&&!Array.isArray(x);
/* Mezcla a tres bandas: cambios de aquí y de otro aparato se suman; si tocaron lo mismo, gana lo de aquí */
function mezcla(b,l,r){if(esO(l)&&esO(r)){const o={};for(const k of new Set([...Object.keys(l),...Object.keys(r)])){const v=mezcla(esO(b)?b[k]:undefined,l[k],r[k]);if(v!==undefined)o[k]=v}return o}return J(l)===J(b)?r:l}
const nube={col:null,listo:false,env:{},viejos:{},espera:null,enviando:false,falla:false,bajar:null};
const sucios=()=>{const p=parte(db),e=nube.env;return[...new Set([...Object.keys(p),...Object.keys(e)])].filter(k=>p[k]!==e[k]&&!(e[k]===undefined&&p[k]===VAC[k]))};
const estado=()=>{if(!nube.col)return'Viven solo en este teléfono.';const n=sucios().length;return n?(local?'Hay cambios guardados en este teléfono que aún no llegan a tu cuenta.':'Hay cambios sin guardar. No cierres la app.'):'Están guardados en tu cuenta de Claude y solo tú los ves.'};
const pon=(k,v)=>{if(v===undefined)delete nube.env[k];else nube.env[k]=v},refresca=()=>{if($('es'))$('es').textContent=estado()};
const docs=s=>Object.fromEntries(s.docs.map(x=>[x.id,J(x.data())]));
async function envia(){if(!nube.col||!nube.listo||nube.enviando)return;nube.enviando=true;let n=0,s;
 while((s=sucios()).length){const p=parte(db),r=await Promise.allSettled((s.includes('base')?['base']:s.slice(0,4)).map(async k=>{const v=p[k],d=nube.col.doc(k);await(v===undefined?d.delete():d.set(L(v)));(nube.viejos[k]??=new Set).add(nube.env[k]);pon(k,v)}));enLocal();refresca();
  const e=r.find(x=>x.status=='rejected')?.reason;if(!e){if(nube.falla&&!sucios().length){nube.falla=false;aviso('Ya quedó guardado en tu cuenta')}n=0;continue}
  if(/quota|invalid|transform/.test(e.code)){aviso('Tu cuenta no aceptó el cambio. Descarga una copia en Progreso.');break}
  if(!nube.falla){nube.falla=true;aviso(local?'Sin conexión. Sigue anotando: se guarda aquí y se envía después':'Sin conexión. No cierres la app hasta que vuelva')}
  /* Tras un corte: leer la cuenta y sumar lo de otros aparatos antes de volver a escribir */
  for(let bien=false;!bien;){await new Promise(z=>setTimeout(z,Math.min(60,2**++n)*1e3));try{const c=await nube.col.get();if(!c.metadata.fromCache){llega(docs(c));bien=!nube.espera}}catch(x){}}}
 nube.enviando=false;refresca()}
function llega(m){if($('sh').open){nube.espera=m;return}nube.espera=null;const pri=!nube.listo,antes={...nube.env},p=parte(db),q={...p};let cam=false;
 /* La cuenta vacía de golpe no borra lo de aquí: se vuelve a enviar */
 if(!Object.keys(m).length)nube.env={};
 else for(const k of new Set([...Object.keys(m),...Object.keys(antes)])){const r=m[k],e=antes[k],l=p[k];if(r===e||nube.viejos[k]?.has(r))continue;pon(k,r);if(l===r)continue;q[k]=l===e||e===undefined&&l===VAC[k]?r:J(mezcla(L(e),L(l),L(r)));cam=true}
 if(cam)try{db=limpia(junta(q))}catch(x){nube.env=antes;return aviso('Hay un dato en tu cuenta que no pude leer. Lo de este teléfono sigue igual.')}
 nube.listo=true;if(pri)viejas();enLocal();if(pri||cam){if(!/^(c0|c1|mn)$/.test(document.activeElement?.id))pinta()}envia()}
const pantalla=(t,x)=>{$('ap').innerHTML=`<main class="ej" role="status"><section class="va0">${K.simbolo}<p class="k">${t}</p><p>${x}</p></section></main>`};
async function abreNube(){pantalla('Abriendo tus datos','');const tarde=setTimeout(()=>{if(db)aviso('No alcanzo tu cuenta. Lo que ves puede no ser lo último.');else pantalla('Sigo intentando','No alcanzo tu cuenta. Revisa tu conexión; abriré en cuanto responda.')},1e4);
 const use=n=>window.claude?.use?window.claude.use(n).catch(()=>null):null,[d,u]=await Promise.all([use('db'),use('user')]),id=await u?.id();use('downloads')?.then(x=>{nube.bajar=x;if(db&&vi.p=='progreso'&&!$('sh').open)pinta()});
 if(!d||!id){clearTimeout(tarde);return pantalla('No pude abrir tus datos','Entra con tu cuenta de Claude y vuelve a abrir Serie. No se borró nada.')}
 CLAVE='serie.v2.'+id;nube.col=d.collection('data/users/'+id);try{const o=JSON.parse(localStorage.getItem(CLAVE));if(o){db=limpia(o.db);nube.env=o.env;pinta()}}catch(e){}
 const oye=()=>nube.col.onSnapshot(s=>{const m=docs(s);
  if(s.metadata.fromCache){if(!db&&s.docs.length)try{db=limpia(junta(m));nube.env=m;pinta()}catch(e){db=undefined}return}
  if(s.metadata.hasPendingWrites)return;clearTimeout(tarde);db??=vacia();llega(m)},e=>{clearTimeout(tarde);if(e.code=='unavailable')return setTimeout(oye,2e4);if(db)aviso('Se cortó la conexión con tu cuenta. Cierra y vuelve a abrir Serie.');else pantalla('No pude abrir tus datos','Cierra y vuelve a abrir Serie. No se borró nada.')});oye()}
$('sh').addEventListener('close',()=>nube.espera&&llega(nube.espera));
