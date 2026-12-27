// uso: node render_stati.js pagina.html stati.json outdir   -> outdir/s0000.png ...   (stati: [{vis:[..],att:id|null,pr:0..1}])
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [,,html,st,out]=process.argv;const S=JSON.parse(fs.readFileSync(st));fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
await p.goto('file://'+html);await p.waitForTimeout(400);
for(let i=0;i<S.length;i++){await p.evaluate(s=>stato(s.vis,s.att,s.pr,s.nuovi),S[i]);
 await p.screenshot({path:`${out}/s${String(i).padStart(4,'0')}.png`});}
await b.close()})()
