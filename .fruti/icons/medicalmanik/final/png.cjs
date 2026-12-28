// Exporta png/ (con transparencia) y lamina.png. Uso: node png.cjs
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const D=__dirname,b=await chromium.launch();
for(const k of ['medicalmanik','expediente','agenda','compras','farmacia','impulsa','grupos','administracion','ecosistema'])for(const z of [16,32,64,128,512]){
const p=await b.newPage({viewport:{width:z,height:z}});await p.setContent(`<style>body{margin:0}img{display:block}</style><img width=${z} height=${z} src="data:image/svg+xml;base64,${fs.readFileSync(`${D}/svg/${k}.svg`).toString('base64')}">`);await p.screenshot({path:`${D}/png/${k}-${z}.png`,omitBackground:true});await p.close()}
const p=await b.newPage({viewport:{width:1212,height:900}});await p.goto('file://'+D+'/lamina.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:D+'/lamina.png',fullPage:true});await b.close()})()
