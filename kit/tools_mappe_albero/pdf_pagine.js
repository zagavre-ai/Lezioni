// uso: node pdf_pagine.js uscita.pdf pagina1.html pagina2.html ...   (A4 orizzontale, una pagina per mappa, testo vero)
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [,,out,...pages]=process.argv;const b=await chromium.launch();const outs=[];
for(let i=0;i<pages.length;i++){const p=await b.newPage();await p.goto('file://'+pages[i]);await p.waitForTimeout(300);
 await p.evaluate(()=>stato([...document.querySelectorAll('.n,svg path')].map(e=>e.id),null));
 await p.addStyleTag({content:'@page{size:1122.52px 793.7px;margin:0}html,body{width:1122.52px!important;height:793.7px!important;overflow:hidden}#clip{position:absolute;left:0;top:0;width:1122.52px;height:793.7px;overflow:hidden}#wrap{position:absolute;left:0;top:81px;width:1920px;height:1080px;transform:scale(.58464);transform-origin:0 0}.foot{position:absolute;left:34px;bottom:18px;font:600 12px FigS;color:#2060AF}.pg{position:absolute;right:34px;bottom:18px;font:600 12px FigS;color:#2060AF}'});
 await p.evaluate(()=>{const w=document.createElement('div');const cl=document.createElement('div');cl.id='clip';w.id='wrap';[...document.body.children].forEach(c=>{if(c.tagName!='SCRIPT')w.appendChild(c)});cl.appendChild(w);document.body.appendChild(cl)});
 await p.evaluate(([t,n])=>{const a=document.createElement('div');a.className='foot';a.textContent=t;const c=document.createElement('div');c.className='pg';c.textContent='Pagina '+n;document.body.appendChild(a);document.body.appendChild(c)},[process.env.FOOT||'',(+process.env.PAGE0||2)+i]);
 const f=`${out}.${i}.pdf`;await p.pdf({path:f,width:'1122.52px',height:'793.7px',printBackground:true,pageRanges:'1'});outs.push(f);await p.close()}
await b.close();console.log(outs.join('\n'))})()
