const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.argv[2]);await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:process.argv[3],width:'297mm',height:'210mm',printBackground:true,scale:0.5846,margin:{top:0,right:0,bottom:0,left:0}});await b.close()})();
