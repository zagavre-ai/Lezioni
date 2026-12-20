// uso: node render.js jobs.json  ; jobs=[{html,out,js?,transparent?}]
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{
 const jobs=JSON.parse(fs.readFileSync(process.argv[2]));
 const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:1920,height:1080},deviceScaleFactor:1});
 const p=await ctx.newPage();let cur=null;
 for(const j of jobs){
   if(fs.existsSync(j.out)&&!process.env.FORCE)continue;
   if(cur!==j.html){await p.goto('file://'+path.resolve(j.html));await p.evaluate(()=>document.fonts.ready);cur=j.html;}
   if(j.js){const r=await p.evaluate(j.js);if(r&&r.warn)console.log('WARN',j.out,JSON.stringify(r));}
   await p.screenshot({path:j.out,omitBackground:!!j.transparent});
 }
 await b.close();
})();
