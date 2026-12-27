const {chromium}=require('playwright');
const MAT="Tecnologie dei materiali e dei processi produttivi e organizzativi della moda";
const css=`*{margin:0;box-sizing:border-box}body{width:1920px;height:1080px;background:radial-gradient(ellipse at 30% 20%,#173a82 0%,#0B1530 60%);color:#fff;font-family:'Figtree';display:flex;flex-direction:column;justify-content:center;padding:0 160px;position:relative}
.lab{font-weight:700;font-size:38px;letter-spacing:4px;color:#FFE600;text-transform:uppercase;margin-bottom:28px}h1{font-family:'Bricolage Grotesque';font-weight:800;font-size:112px;line-height:1.05}
.bar{position:absolute;left:160px;bottom:140px;width:240px;height:10px;background:#FFE600;border-radius:5px}#foot{position:absolute;left:160px;bottom:30px;font-weight:700;font-size:22px;color:#8FA2CF}`;
(async()=>{const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1920,height:1080}});
await pg.setContent(`<html><head><style>${css}</style></head><body><div class="lab">Ripasso</div><h1>Quello che abbiamo visto<br>nella parte precedente</h1><div class="bar"></div><div id="foot">${MAT}</div></body></html>`);
await pg.screenshot({path:'../p3/SP0.png'});await br.close();})();
