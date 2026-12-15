const {chromium}=require('playwright');const fs=require('fs');
const T=JSON.parse(fs.readFileSync('titles_P1.json'));
const css=`*{margin:0;box-sizing:border-box}body{width:1920px;height:1080px;background:radial-gradient(ellipse at 30% 20%,#173a82 0%,#0B1530 60%);color:#fff;font-family:'Figtree';display:flex;flex-direction:column;justify-content:center;padding:0 160px;position:relative;overflow:hidden}
.lab{font-weight:700;font-size:38px;letter-spacing:4px;color:#FFE600;text-transform:uppercase;margin-bottom:28px}
h1{font-family:'Bricolage Grotesque';font-weight:800;font-size:112px;line-height:1.05;max-width:1500px}
.sub{font-weight:600;font-size:40px;margin-top:40px;color:#C9D6F2}
.bar{position:absolute;left:160px;bottom:140px;width:240px;height:10px;background:#FFE600;border-radius:5px}
#foot{position:absolute;left:160px;bottom:30px;font-weight:700;font-size:22px;color:#8FA2CF}`;
const MAT="Tecnologie dei materiali e dei processi produttivi e organizzativi della moda";
(async()=>{const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1920,height:1080}});
 let i=1;for(const k of ['A1','A2','A3','A4','A5']){
  const t=T[k];
  await pg.setContent(`<html><head><style>${css}</style></head><body><div class="lab">Argomento ${i}</div><h1>${t}</h1><div class="bar"></div><div id="foot">${MAT}</div></body></html>`);
  await pg.screenshot({path:`../p1/T${i}.png`});
  await pg.setContent(`<html><head><style>${css}</style></head><body><div class="lab">Quiz</div><h1>${t}</h1><div class="sub">5 domande · per continuare serve almeno l'80%</div><div class="bar"></div><div id="foot">${MAT}</div></body></html>`);
  await pg.screenshot({path:`../p1/Q${i}.png`});i++;}
 await br.close();})();
