const {chromium}=require('playwright');const out=process.argv[2],S=+process.argv[3]||1;
(async()=>{const b=await chromium.launch(),u='file://'+__dirname+'/pin.html';
await Promise.all([['reposo',390,844,''],['dos',390,844,'dos'],['mal',390,844,'mal'],['bloqueado',390,844,'bloqueado'],['crear',390,844,'crear'],['facil',390,844,'facil'],['confirmar',390,844,'confirmar'],['largo',390,844,'largo'],['chico',320,568,'mal'],['bajo',844,390,'dos'],['mediano',834,1112,'tres'],['amplio',1440,900,'tres']].map(async([n,w,h,k])=>{
const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:S});p.on('pageerror',e=>console.log(n,e.message));await p.goto(u+'#'+k);await p.waitForTimeout(1900);await p.screenshot({path:`${out}/${n}.png`});await p.close()}));await b.close()})()
