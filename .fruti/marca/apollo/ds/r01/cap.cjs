const {chromium}=require('playwright');const [,,src,out,w]=process.argv;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:+w||1240,height:400},deviceScaleFactor:1});await p.goto('file://'+require('path').resolve(src));await p.waitForTimeout(300);await p.screenshot({path:out,fullPage:true});await b.close();})();
