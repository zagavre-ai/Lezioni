const {chromium}=require('playwright');const fs=require('fs');
const T=JSON.parse(fs.readFileSync('titles_P3.json'));
const MAT="Tecnologie dei materiali e dei processi produttivi e organizzativi della moda";
const O='../p3/';const ARGS=['C1','C2','C3','C4','C5'];
const base=`*{margin:0;box-sizing:border-box}body{width:1920px;height:1080px;position:relative;overflow:hidden;font-family:'Figtree'}
#foot{position:absolute;left:80px;bottom:26px;font-weight:700;font-size:22px}
.dark{background:radial-gradient(ellipse at 30% 20%,#173a82 0%,#0B1530 60%);color:#fff}.dark #foot{color:#8FA2CF}
.white{background:#fff;color:#0B1530}.white #foot{color:#5B6580}
h1{font-family:'Bricolage Grotesque';font-weight:800}
.lab{font-weight:700;font-size:34px;letter-spacing:4px;color:#FFE600;text-transform:uppercase}`;
function wrap(cls,body,css=''){return `<html><head><style>${base}${css}</style></head><body class="${cls}">${body}<div id="foot">${MAT}</div></body></html>`}
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
(async()=>{const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1920,height:1080}});
const shot=async(h,f,omit)=>{await pg.setContent(h);await pg.screenshot({path:O+f,omitBackground:!!omit});};

// COVER (fino a 2 versioni: senza e con tondo)
const covCss=`h1.t{position:absolute;left:100px;top:90px;font-size:104px;line-height:1.05;color:#2060AF;width:1250px}
.sub{position:absolute;left:104px;top:330px;font-weight:700;font-size:36px;color:#0B1530;width:1200px}
ol{position:absolute;left:104px;top:410px;font-size:38px;line-height:1.45;width:820px;list-style:none;font-weight:600}
ol li::before{content:'';display:inline-block;width:14px;height:14px;border-radius:50%;background:#FFE600;border:2px solid #0B1530;margin-right:16px}
#im{position:absolute;left:1000px;top:520px;width:840px;height:469px;object-fit:cover}
#band{position:absolute;left:1466px;top:300px;width:380px;background:#FFE600;border-radius:14px;padding:14px 18px;box-shadow:0 8px 18px rgba(60,70,90,.18)}#band b{display:block;font-weight:700;font-size:28px}#band span{display:block;font-weight:600;font-size:19px;margin-top:6px}`;
const imgf=n=>'file:///home/user/lez02/p3/img/'+n+'.png';
const cov=(band)=>wrap('white',`<h1 class="t">Preparazione, parte II</h1><div class="sub">${MAT}</div><ol>${ARGS.map(k=>`<li>${T[k]}</li>`).join('')}</ol><img id="im" src="${imgf('IMG_P3_macchine')}">${band?`<div id="band"><b>Prof.ssa Piera Caputi</b><span>${MAT}</span></div>`:''}`,covCss);
await shot(cov(false),'COVD.png');

await br.close();})();
