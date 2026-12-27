const { chromium } = require('playwright');
const fs=require('fs');
(async()=>{
  const [,, svg, out, scale] = process.argv; const s=parseFloat(scale||'1');
  const txt=fs.readFileSync(svg,'utf8'); const m=txt.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/); const W=Math.round(+m[1]), H=Math.round(+m[2]);
  const b=await chromium.launch(); const p=await b.newPage({viewport:{width:W,height:H},deviceScaleFactor:s});
  await p.setContent(`<html><body style="margin:0;background:#fff">${txt}</body></html>`);
  await p.waitForTimeout(150); await p.screenshot({path:out,clip:{x:0,y:0,width:W,height:H}});
  await b.close();
})();
