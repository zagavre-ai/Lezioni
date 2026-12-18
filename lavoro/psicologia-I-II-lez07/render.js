// uso: node render.js manifest.json   manifest: [{html:"file.html", png:"out.png", w:1920,h:1080, transparent:false}]
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const jobs=JSON.parse(fs.readFileSync(process.argv[2]));const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1920,height:1080}});
for(const j of jobs){await p.setViewportSize({width:j.w||1920,height:j.h||1080});await p.goto('file://'+j.html);await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:j.png,omitBackground:!!j.transparent});}
await b.close();console.log('rendered',jobs.length)})();
