const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const jobs=JSON.parse(fs.readFileSync(process.argv[2]));const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1920,height:1080}});
for(const j of jobs){await p.goto('file://'+j.html);await p.evaluate(()=>document.fonts.ready);
 const m=await p.evaluate(()=>{const o={};document.querySelectorAll('[data-m]').forEach(e=>{const r=e.getBoundingClientRect();o[e.dataset.m]=[r.left,r.top,r.right,r.bottom]});return o});
 await p.screenshot({path:j.out,omitBackground:!!j.t});if(j.meta)fs.writeFileSync(j.meta,JSON.stringify(m));}
await b.close()})();
