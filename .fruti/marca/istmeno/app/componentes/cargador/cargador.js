// const c = Cargador.abrir({texto:'Guardando lote 24-034'}); await guardar(); c.listo('Lote guardado')   ·   c.fallo({...})   ·   c.cerrar()
const Cargador=(()=>{
  const T={espera:400,minimo:700,lento:8000,listo:1100};
  const y=x=>40.5-8*Math.sin(2*Math.PI*x/60),pts=[];for(let x=-420;x<=480;x+=1)pts.push(x+' '+y(x).toFixed(2));
  const linea='M'+pts.join('L');let n=0;
  function crear(){const id='cargador-'+(++n),d=document.createElement('dialog');d.className='cargador';d.tabIndex=-1;d.setAttribute('aria-labelledby',id+'-t');
    d.innerHTML=`<div class="cargador__velo"></div><div class="cargador__cuerpo"><svg class="cargador__jicara" viewBox="0 0 60 50" aria-hidden="true"><defs><mask id="${id}-m" maskUnits="userSpaceOnUse" x="-20" y="-40" width="100" height="100"><rect x="-20" y="-40" width="100" height="100" fill="#fff"/><path class="cargador__corre" d="${linea}V140H-420Z" fill="#000" stroke="#000" stroke-width="5.2"/></mask></defs><g mask="url(#${id}-m)"><g class="cargador__flota"><circle class="cargador__disco" cx="30" cy="30" r="30"/><path class="cargador__check" d="M19 21l8 8 14-15"/><path class="cargador__alto" d="M30 6v9.5M30 22.5v.1"/></g></g><path class="cargador__onda cargador__corre" d="${linea}V50.5H-420Z"/></svg>
<div class="cargador__hoja"><div role="status"><p class="cargador__texto" id="${id}-t"></p><p class="cargador__detalle"></p></div><div class="cargador__acciones" hidden><button type="button" class="boton"></button><button type="button" class="enlace"></button></div></div></div>`;return d}
  function abrir({texto,detalle='',fondo='velo',alCancelar=null}){
    const d=crear(),q=s=>d.querySelector(s),B=q('.boton'),E=q('.enlace'),A=q('.cargador__acciones');let vivo=true,visto=0,t=[],salida=null;
    const limpia=()=>{t.forEach(clearTimeout);t=[]},luego=(f,ms)=>t.push(setTimeout(f,ms));
    const poner=(e,a,b,p,s)=>{d.dataset.estado=e;q('.cargador__texto').textContent=a;q('.cargador__detalle').textContent=b||'';q('.cargador__detalle').hidden=!b;
      B.hidden=!p;E.hidden=!s;A.hidden=!p&&!s;if(p){B.textContent=p[0];B.onclick=p[1]}if(s){E.textContent=s[0];E.onclick=s[1]}salida=s?s[1]:null};
    const ver=()=>{if(!visto){visto=performance.now();d.dataset.visible=''}};
    const cerrar=()=>{if(!vivo)return;vivo=false;limpia();delete d.dataset.visible;d.dataset.fondo='velo';const fin=()=>{d.close();d.remove()};visto&&!matchMedia('(prefers-reduced-motion:reduce)').matches?setTimeout(fin,320):fin()};
    // respeta el mínimo visible para que no parpadee
    const alMinimo=f=>{limpia();const falta=visto?T.minimo-(performance.now()-visto):0;falta>0?luego(f,falta):f()};
    d.addEventListener('cancel',e=>{e.preventDefault();salida&&salida()});
    d.dataset.fondo=fondo;d.dataset.estado='cargando';document.body.append(d);d.showModal();d.focus();
    const empezar=()=>{poner('cargando',texto,detalle);luego(()=>poner('lento',texto,'Está tardando más de lo normal. No cierres la app.',null,alCancelar&&['Cancelar',()=>{cerrar();alCancelar()}]),T.lento)};
    if(fondo==='opaco'){ver();empezar()}else luego(()=>{ver();empezar()},T.espera);
    return{cerrar:()=>alMinimo(cerrar),
      listo:m=>{if(!visto&&!m)return cerrar();alMinimo(()=>{ver();poner('listo',m||'Listo');luego(cerrar,T.listo)})},
      fallo:({titulo,detalle,alReintentar})=>alMinimo(()=>{ver();poner('fallo',titulo,detalle,alReintentar&&['Reintentar',()=>{cerrar();alReintentar()}],['Volver',cerrar]);(alReintentar?B:E).focus()})}}
  return{abrir,T}})();
