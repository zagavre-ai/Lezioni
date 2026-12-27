// node render4.js check/manifest.json  -> check/<nome>_mio4x.png e check/<nome>_testi.json
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const man=JSON.parse(fs.readFileSync(process.argv[2]));const b=await chromium.launch();
const p=await b.newPage({deviceScaleFactor:4,viewport:{width:1400,height:1000}});
for(const m of man){const svg=fs.readFileSync(m.svg,'utf8');
 await p.setContent(`<html><body style="margin:0;background:#fff">${svg}</body></html>`);await p.waitForTimeout(250);
 const el=await p.$('svg');const bb=await el.boundingBox();
 const T=await p.evaluate(()=>{const r=document.querySelector('svg').getBoundingClientRect();return [...document.querySelectorAll('text')].map(t=>{const q=t.getBoundingClientRect();return {t:t.textContent,x:q.x-r.x,y:q.y-r.y,w:q.width,h:q.height}})});
 await el.screenshot({path:m.svg.replace('.svg','_mio4x.png')});
 fs.writeFileSync(m.svg.replace('.svg','_testi.json'),JSON.stringify(T));}
await b.close();})();
