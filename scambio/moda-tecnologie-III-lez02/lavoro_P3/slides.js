const {chromium}=require('playwright');
const fs=require('fs');
const [,, cardsFile, outDir, titlesFile]=process.argv;
const cards=JSON.parse(fs.readFileSync(cardsFile));
const titles=JSON.parse(fs.readFileSync(titlesFile));
const MATERIA="Tecnologie dei materiali e dei processi produttivi e organizzativi della moda";
const CSS=`
@font-face{font-family:'Bricolage Grotesque';font-weight:800;src:local('Bricolage Grotesque ExtraBold'),local('BricolageGrotesque-ExtraBold')}
*{box-sizing:border-box;margin:0}
body{width:1920px;height:1080px;background:#fff;position:relative;overflow:hidden;font-family:'Figtree',sans-serif;color:#0B1530}
h1{position:absolute;left:80px;top:46px;width:1300px;font-family:'Bricolage Grotesque';font-weight:800;font-size:58px;line-height:1.08;color:#2060AF}
#cards{position:absolute;left:80px;top:170px;width:1300px}
.card{position:relative;font-size:40px;line-height:1.34;padding:22px 30px 22px 56px;border-radius:18px;border:5px solid #E3E8F2;background:#fff;margin-bottom:22px;box-shadow:0 8px 22px rgba(60,70,90,.13);opacity:.55}
.card.on{opacity:1;border-color:#FFE600;box-shadow:0 0 0 6px rgba(255,230,0,.35),0 8px 22px rgba(60,70,90,.16)}
.card .dot{position:absolute;left:22px;top:34px;width:18px;height:18px;border-radius:50%;background:#C9D1E3}
.card.on .dot{background:#FFE600;border:2px solid #0B1530}
#band{position:absolute;left:1466px;top:300px;width:380px;background:#FFE600;border-radius:14px;padding:14px 18px;box-shadow:0 8px 18px rgba(60,70,90,.18)}
#band b{display:block;font-weight:700;font-size:28px;line-height:1.15}
#band span{display:block;font-weight:600;font-size:19px;line-height:1.2;margin-top:6px}
#foot{position:absolute;left:80px;bottom:26px;font-weight:700;font-size:22px;color:#5B6580}
`;
function html(title,items,active,page){
  return `<html><head><style>${CSS}</style></head><body><h1>${title}</h1><div id="cards">${items.map((t,i)=>`<div class="card${i===active?' on':''}"><div class="dot"></div>${t.replace(/&/g,'&amp;').replace(/</g,'&lt;')}</div>`).join('')}</div>
<div id="band"><b>Prof.ssa Piera Caputi</b><span>${MATERIA}</span></div>
<div id="foot">${MATERIA} · Pagina ${page}</div></body></html>`;
}
(async()=>{
  const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1920,height:1080}});
  const manifest={};let page=1;
  for(const k of Object.keys(cards)){
    if(k==='A0')continue;
    const cs=cards[k].cards; const title=titles[k];
    // measure heights
    await pg.setContent(html(title,cs.map(c=>c.testo),-1,1));
    const hs=await pg.$$eval('.card',els=>els.map(e=>e.offsetHeight+22));
    // group
    const groups=[];let cur=[],h=0;
    cs.forEach((c,i)=>{ if(cur.length&&(cur.length>=3||h+hs[i]>790)){groups.push(cur);cur=[];h=0;} cur.push(i);h+=hs[i];});
    if(cur.length)groups.push(cur);
    const states=[];
    for(const g of groups){
      for(const i of g){
        const fn=`${outDir}/${k}_${String(i).padStart(3,'0')}.png`;
        await pg.setContent(html(title,g.map(j=>cs[j].testo),g.indexOf(i),page));
        await pg.screenshot({path:fn});
        states.push({png:fn,t0:cs[i].t0,t1:cs[i].t1,slide:page});
      }
      page++;
    }
    manifest[k]={states,dur:cards[k].dur,groups:groups.length};
    console.log(k,cs.length,'cards',groups.length,'slides');
  }
  fs.writeFileSync(outDir+'/manifest.json',JSON.stringify(manifest));
  await br.close();
})();
