// uso: node render.js lista.json   (lista = [{html:"file.html", png:"file.png", transp:false}])
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const L=JSON.parse(fs.readFileSync(process.argv[2]));
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:1});
const out=[];
for(const j of L){await p.goto('file://'+j.html);await p.evaluate(()=>document.fonts.ready);
 const ov=await p.evaluate(()=>{const r=[];document.querySelectorAll('[data-fit]').forEach(e=>{if(e.scrollHeight>e.clientHeight+1||e.getBoundingClientRect().bottom>parseFloat(e.dataset.fit))r.push(e.dataset.id||e.className)});return r});
 await p.screenshot({path:j.png,omitBackground:!!j.transp});if(ov.length)out.push([j.png,ov]);}
await b.close();console.log(JSON.stringify(out));})();
