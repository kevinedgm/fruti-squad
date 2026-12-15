const {chromium}=require('playwright');const fs=require('fs');const d=process.argv[2];
const est=['apagado','despegando','activo','falló'];
const svg=(v,i,n)=>fs.readFileSync((v=='c'?'variantes':'r02/variantes')+`/estado-${v}${i}.svg`,'utf8').replace('<svg ',`<svg width="${n}" height="${n}" `);
const bloque=(bg,fg,ac)=>`<div style="background:${bg};color:${fg};--icono-acento:${ac};padding:16px 20px">`+['c','d'].map(v=>
 `<div style="display:flex;gap:28px;align-items:center;margin:10px 0"><b style="width:18px">${v.toUpperCase()}</b>`+[1,2,3,4].map(i=>
  `<div style="display:flex;flex-direction:column;align-items:center;gap:6px"><div style="display:flex;gap:10px;align-items:end">${[14,16,20,24,48].map(n=>svg(v,i,n)).join('')}</div><span style="opacity:.7">${est[i-1]}</span></div>`).join('')+'</div>'+
 `<div style="display:flex;gap:16px;align-items:center;margin:4px 0 14px 46px;font-size:14px">`+[1,2,3,4].map(i=>`<span style="display:flex;gap:6px;align-items:center">${svg(v,i,16)}<span>Servicio ${['api','web','cola','db'][i-1]} · ${est[i-1]}</span></span>`).join('')+'</div>').join('')+'</div>';
const html=`<body style="margin:0;font:13px system-ui,sans-serif">${bloque('#F4F3F8','#0B0A14','#6D28D9')}${bloque('#07061A','#EEEAF8','#A585FF')}</body>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1250,height:300},deviceScaleFactor:1});await p.setContent(html);await p.screenshot({path:'r02/banco-estados.png',fullPage:true});await b.close();})();
