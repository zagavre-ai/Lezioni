// uso: node render.js lista.json   (lista = [{html:path, png:path, transparent:bool}])
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const L=JSON.parse(fs.readFileSync(process.argv[2]));const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:1});
for(const it of L){await p.goto('file://'+it.html);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(80);
 await p.screenshot({path:it.png,omitBackground:!!it.transparent});const t=await p.evaluate(()=>document.title);if(t)console.log(it.png.split('/').pop(),t);}
await b.close();})();
