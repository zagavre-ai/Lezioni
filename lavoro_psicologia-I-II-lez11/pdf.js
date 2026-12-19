const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const jobs=JSON.parse(fs.readFileSync(process.argv[2]));
const b=await chromium.launch({args:['--no-sandbox','--allow-file-access-from-files']});
const p=await b.newPage({viewport:{width:1920,height:1080}});
for(const j of jobs){await p.goto('file://'+j.html);await p.waitForTimeout(80);
 await p.pdf({path:j.pdf,width:'1920px',height:'1080px',printBackground:true,pageRanges:'1'});}
await b.close();})();
