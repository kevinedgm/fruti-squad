const {chromium}=require('playwright'),fs=require('fs');const out=process.argv[2],S=+process.argv[3]||1;
(async()=>{const b=await chromium.launch();const u='file://'+__dirname+'/entrada.html';
for(const [n,w,h,k] of [['reposo',390,844,''],['recordada',390,844,'recordada'],['teclado',390,480,'teclado'],['vacios',390,844,'vacios'],['mal',390,844,'mal'],['red',390,844,'red'],['enviando',390,844,'enviando'],['listo',390,844,'listo'],['largo',390,844,'largo'],['chico',320,568,''],['mediano',834,1112,''],['amplio',1440,900,'recordada']]){
const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:S});await p.goto(u+(k?'#'+k:''));if(k==='teclado')await p.focus('#clave');await p.waitForTimeout(1900);await p.screenshot({path:`${out}/${n}.png`});await p.close()}
await b.close()})()
