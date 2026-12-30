// Pinta el esqueleto real del sistema para tres apps y guarda su HTML quieto en pantallas.json
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const P=__dirname+'/../design-system/project/components/',b=await chromium.launch(),o={};
const s=fs.readFileSync(P+'AppShell/preview.html','utf8');for(const k of ['expediente','agenda','impulsa']){const p=await b.newPage();await p.setContent(s.replace("let app='expediente'",`let app='${k}'`));o[k]=await p.evaluate(()=>document.getElementById('sh').outerHTML)}
o.css=s.match(/<style>([\s\S]*?)<\/style>/)[1];fs.writeFileSync(__dirname+'/pantallas.json',JSON.stringify(o));await b.close()})()
