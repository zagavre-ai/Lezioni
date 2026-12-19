const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const jobs=JSON.parse(fs.readFileSync(process.argv[2]));
const b=await chromium.launch({args:['--no-sandbox','--allow-file-access-from-files']});
const p=await b.newPage({viewport:{width:1920,height:1080}});
for(const j of jobs){await p.goto('file://'+j.html);await p.waitForTimeout(60);
 const ov=await p.evaluate(()=>{const c=document.getElementById('cards');if(!c)return 0;return c.getBoundingClientRect().bottom});
 if(ov>1015)console.log('OVERFLOW',j.png,ov);
 await p.screenshot({path:j.png,omitBackground:!!j.t});}
await b.close();})();
