// uso: node shot.js lista.json   (lista = [[html,png,transparent?],...])
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const L=JSON.parse(fs.readFileSync(process.argv[2]));const b=await chromium.launch();
const pg=await b.newPage({viewport:{width:1920,height:1080}});
for(const [h,o,tr] of L){ if(fs.existsSync(o)&&fs.existsSync(o.replace('.png','.txt'))) continue; await pg.goto('file://'+h);await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(60);
 if(!fs.existsSync(o)) await pg.screenshot({path:o,omitBackground:!!tr});
 fs.writeFileSync(o.replace('.png','.txt'),await pg.evaluate(()=>document.body.innerText));}
await b.close();})();
