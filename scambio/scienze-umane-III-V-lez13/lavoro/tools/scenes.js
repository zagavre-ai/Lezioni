// ---------- A1: forme storiche ----------
SC.A1={init(sp){
 // scala di 5 gradini
 for(let i=0;i<5;i++){add('g'+i,`<div style="left:${300+i*90}px;top:${760-i*110}px;width:${1320-i*180}px;height:92px;border-radius:18px;background:${['#CFE8FA','#B8DCF5','#9FCDEF','#86BEE8','#2060AF'][i]}"></div>`)}
 add('gl',`<div class=t style="left:300px;top:850px;width:1320px;font-size:42px;color:#2060AF">livelli sovrapposti · risorse diverse</div>`);
 const col=[330,960,1590];
 const T=['Schiavitù','Caste','Società occidentali'];
 for(let i=0;i<3;i++){add('c'+i,`<div class=card style="left:${col[i]-290}px;top:240px;width:580px;height:620px"></div>`);add('h'+i,`<div class=t style="left:${col[i]-280}px;top:560px;width:560px;font-family:BG;font-weight:800;font-size:46px;color:#2060AF">${T[i]}</div>`)}
 // icona catena
 add('i0',`<svg style="left:${col[0]-130}px;top:280px" width=260 height=240 viewBox="0 0 260 240"><g fill=none stroke="#0B1530" stroke-width=16><rect x=20 y=60 width=130 height=90 rx=45 /><rect x=110 y=90 width=130 height=90 rx=45 stroke="#2060AF"/></g></svg>`);
 add('x0',`<div class=t style="left:${col[0]-270}px;top:640px;width:540px;font-size:34px;font-weight:600">privati della libertà personale e considerati proprietà altrui<br><span style="color:#2060AF">Aristotele: «naturale» · i romani: punizione</span></div>`);
 // icona caste: 4 barre + paria
 const cn=['sacerdoti','guerrieri','mercanti e artigiani','servi'];
 let s='';cn.forEach((n,i)=>{s+=`<rect x=${30+i*8} y=${i*52} width=${300-i*16} height=44 rx=10 fill="${['#FFF3B0','#CFF0DC','#CFE8FA','#E3D9F5'][i]}" stroke="#0B1530" stroke-width=3 /><text x=180 y=${i*52+30} text-anchor=middle font-family=FG font-weight=700 font-size=26 fill="#0B1530">${n}</text>`});
 s+=`<rect x=60 y=235 width=240 height=44 rx=10 fill=none stroke="#E8873F" stroke-width=4 stroke-dasharray="10 8"/><text x=180 y=265 text-anchor=middle font-family=FG font-weight=800 font-size=26 fill="#0B1530">paria</text>`;
 add('i1',`<svg style="left:${col[1]-180}px;top:270px" width=360 height=290 viewBox="0 0 360 290">${s}</svg>`);
 add('x1',`<div class=t style="left:${col[1]-270}px;top:640px;width:540px;font-size:34px;font-weight:600">si appartiene per nascita, senza possibilità di uscita<br><span style="color:#2060AF">fuori dalle caste: i paria, gli intoccabili</span></div>`);
 // bilancia
 add('i2',`<svg style="left:${col[2]-150}px;top:280px" width=300 height=250 viewBox="0 0 300 250"><g stroke="#0B1530" stroke-width=10 fill=none stroke-linecap=round><line x1=150 y1=20 x2=150 y2=210 /><line x1=50 y1=60 x2=250 y2=60 /><line x1=90 y1=215 x2=210 y2=215 /><path d="M50 60 L20 140 H80 Z" fill="#CFE8FA" /><path d="M250 60 L220 140 H280 Z" fill="#CFE8FA"/></g></svg>`);
 add('x2',`<div class=t style="left:${col[2]-270}px;top:640px;width:540px;font-size:34px;font-weight:600">tutti uguali di fronte alla legge<br><span style="color:#2060AF">status acquisiti: istruzione e ruolo professionale</span></div>`);
},draw(t,B){
 for(let i=0;i<5;i++){R('g'+i,B[1]+0.4+i*.45,t,60,.6)}
 R('gl',B[1]+2.6,t,20);
 const out=B[2]-.5; const fo=1-E((t-out)/.5);
 for(let i=0;i<5;i++) if(t>out-.1) els['g'+i].style.opacity=Math.min(els['g'+i].style.opacity,fo);
 if(t>out-.1) els.gl.style.opacity=Math.min(els.gl.style.opacity,fo);
 const st=[B[2],B[4],B[6]];
 for(let i=0;i<3;i++){const a=st[i];R('c'+i,a,t,60,.7);R('h'+i,a+.3,t,30);R('i'+i,a+.5,t,30,.8,.2);R('x'+i,a+1.0,t,20)}
 if(t>B[7]){const k=1+.03*Math.sin((t-B[7])*5);for(let i=0;i<3;i++)els['c'+i].style.borderColor='#FFE600'}
}};
// ---------- A2: tre teorie ----------
SC.A2={init(sp){
 const col=[330,960,1590];const H=['Karl Marx','Max Weber','Funzionalismo'];
 for(let i=0;i<3;i++){add('c'+i,`<div class=card style="left:${col[i]-290}px;top:240px;width:580px;height:620px"></div>`);add('h'+i,`<div class=t style="left:${col[i]-280}px;top:262px;width:560px;font-family:BG;font-weight:800;font-size:50px;color:#2060AF">${H[i]}</div>`)}
 add('m1',`<div class=pill style="left:${col[0]-250}px;top:380px;width:230px;background:#FFD9C2;border-color:#E8873F">borghesi</div>`);
 add('m2',`<div class=pill style="left:${col[0]+20}px;top:380px;width:230px;background:#CFE8FA;border-color:#3B8FD0">proletari</div>`);
 add('m3',`<div class=t style="left:${col[0]-270}px;top:480px;width:540px;font-size:34px">mezzi di produzione · conflitto · sfruttamento per il profitto</div>`);
 add('m4',`<div class=pill style="left:${col[0]-250}px;top:700px;width:500px;background:#E3D9F5;border-color:#8A63C9">falsa coscienza</div>`);
 add('w1',`<div class=pill style="left:${col[1]-250}px;top:380px;width:500px;background:#FFF3B0;border-color:#D9B800">economia</div>`);
 add('w2',`<div class=pill style="left:${col[1]-250}px;top:490px;width:500px;background:#CFF0DC;border-color:#3FAF7A">status → ceti</div>`);
 add('w3',`<div class=pill style="left:${col[1]-250}px;top:600px;width:500px;background:#FFD9C2;border-color:#E8873F">potere → partiti</div>`);
 add('w4',`<div class=t style="left:${col[1]-270}px;top:730px;width:540px;font-size:34px">tre dimensioni: classi, ceti, partiti</div>`);
 add('f1',`<div class=t style="left:${col[2]-270}px;top:380px;width:540px;font-size:36px">Davis e Moore:<br>incentivi per chi affronta lunghi sacrifici nei ruoli più rilevanti</div>`);
 add('f2',`<div class=pill style="left:${col[2]-250}px;top:640px;width:500px;background:#E3D9F5;border-color:#8A63C9">obiezioni di Tumin</div>`);
 add('f3',`<div class=t style="left:${col[2]-270}px;top:740px;width:540px;font-size:34px">i privilegi si difendono · l'accesso dipende dalla famiglia d'origine</div>`);
},draw(t,B){
 for(let i=0;i<3;i++){const a=[B[1],B[2],B[3]][i];R('c'+i,a,t,50,.7);R('h'+i,a+.3,t,30)}
 R('m1',B[1]+1.5,t,30,.5,.3);R('m2',B[1]+2.2,t,30,.5,.3);R('m3',B[1]+3.2,t,20);R('m4',B[1]+9,t,30,.6,.2);
 R('w1',B[2]+1.2,t,30,.5,.3);R('w2',B[2]+3.4,t,30,.5,.3);R('w3',B[2]+6.0,t,30,.5,.3);R('w4',B[2]+8,t,20);
 R('f1',B[3]+1.0,t,30);R('f2',B[4]+0.3,t,30,.6,.2);R('f3',B[4]+2.0,t,20);
}};
// ---------- A3: classi medie e mobilità ----------
SC.A3={init(sp){
 add('p0',`<div class=pill style="left:300px;top:260px;width:340px;background:#FFD9C2;border-color:#E8873F">alta borghesia</div>`);
 add('p1',`<div class=pill style="left:170px;top:380px;width:600px;background:#FFF3B0;border-color:#D9B800">classi medie</div>`);
 add('p2',`<div class=pill style="left:100px;top:500px;width:740px;background:#CFE8FA;border-color:#3B8FD0">classe operaia</div>`);
 add('cb',`<div class=t style="left:100px;top:640px;width:740px;font-size:36px"><b style="color:#2060AF">colletti bianchi</b> (Wright Mills): lavoratori della burocrazia<br><b style="color:#2060AF">ambiguità politica</b> (Sylos Labini)</div>`);
 add('om',`<div class=card style="left:60px;top:790px;width:800px;padding:14px;font-size:34px">consumi simili · ma le disuguaglianze restano</div>`);
 // scala mobilità
 let s='';for(let i=0;i<5;i++)s+=`<rect x=${i*110} y=${300-i*55} width=110 height=${40+i*55} fill="${['#E3D9F5','#CFE8FA','#CFF0DC','#FFF3B0','#FFD9C2'][i]}" stroke="#0B1530" stroke-width=4 />`;
 add('sc',`<svg style="left:1060px;top:230px" width=560 height=380 viewBox="0 0 560 380">${s}</svg>`);
 add('up',`<div class=pill style="left:1420px;top:200px;width:380px;background:#CFF0DC;border-color:#3FAF7A">▲ ascendente</div>`);
 add('dn',`<div class=pill style="left:1060px;top:640px;width:380px;background:#FFD9C2;border-color:#E8873F">▼ discendente</div>`);
 add('as',`<div class=pill style="left:1060px;top:760px;width:380px;background:#fff;border-color:#2060AF">assoluta</div>`);
 add('re',`<div class=pill style="left:1460px;top:760px;width:380px;background:#fff;border-color:#2060AF">relativa</div>`);
 add('mt',`<div class=t style="left:1060px;top:170px;width:700px;text-align:left;font-family:BG;font-weight:800;font-size:44px;color:#2060AF;display:none">mobilità sociale</div>`);
},draw(t,B){
 R('p0',B[1]+.8,t,30,.5,.3);R('p1',B[1]+2.0,t,30,.6,.3);R('p2',B[1]+3.2,t,30,.5,.3);
 R('cb',B[2]+1.5,t,20);R('om',B[4]+1.0,t,20);
 R('sc',B[6]+.2,t,40,.8);R('up',B[6]+3.0,t,30,.5,.3);R('dn',B[6]+4.0,t,30,.5,.3);R('as',B[6]+6.0,t,30,.5,.3);R('re',B[6]+6.8,t,30,.5,.3);
}};
// ---------- A4: povertà ----------
SC.A4={init(sp){
 const col=[330,960,1590];const H=['Assoluta','Relativa','Fluttuante'];
 for(let i=0;i<3;i++){add('c'+i,`<div class=card style="left:${col[i]-290}px;top:230px;width:580px;height:560px"></div>`);add('h'+i,`<div class=t style="left:${col[i]-280}px;top:250px;width:560px;font-family:BG;font-weight:800;font-size:50px;color:#2060AF">${H[i]}</div>`)}
 // grafici
 add('g0',`<svg style="left:${col[0]-200}px;top:350px" width=400 height=300 viewBox="0 0 400 300"><line x1=20 y1=150 x2=380 y2=150 stroke="#E8873F" stroke-width=6 stroke-dasharray="14 10"/><rect x=120 y=190 width=160 height=100 fill="#FFD9C2" stroke="#0B1530" stroke-width=4 /><text x=200 y=130 text-anchor=middle font-family=FG font-weight=700 font-size=30>risorse minime</text></svg>`);
 add('t0',`<div class=t style="left:${col[0]-270}px;top:670px;width:540px;font-size:34px">cibo, vestiario e abitazione</div>`);
 add('g1',`<svg style="left:${col[1]-200}px;top:350px" width=400 height=300 viewBox="0 0 400 300"><line x1=20 y1=120 x2=380 y2=120 stroke="#3B8FD0" stroke-width=6 stroke-dasharray="14 10"/><text x=200 y=100 text-anchor=middle font-family=FG font-weight=700 font-size=30>livello medio</text><rect x=140 y=170 width=120 height=120 fill="#CFE8FA" stroke="#0B1530" stroke-width=4 /></svg>`);
 add('t1',`<div class=t style="left:${col[1]-270}px;top:670px;width:540px;font-size:34px">bisogni di base soddisfatti, ma sotto il livello medio</div>`);
 add('g2',`<svg style="left:${col[2]-200}px;top:350px" width=400 height=300 viewBox="0 0 400 300"><polyline id=pl points="20,110 100,110 160,230 220,250 290,170 380,110" fill=none stroke="#8A63C9" stroke-width=10 stroke-linejoin=round stroke-linecap=round /></svg>`);
 add('t2',`<div class=t style="left:${col[2]-270}px;top:670px;width:540px;font-size:34px">nuovi poveri · disagio temporaneo: perdita del lavoro, malattia</div>`);
 add('isu',`<div class=t style="left:60px;top:830px;width:1800px;font-size:40px"><span class=pill style="position:static;display:inline-block;background:#CFF0DC;border-color:#3FAF7A;margin:0 10px">aspettativa di vita</span>+<span class=pill style="position:static;display:inline-block;background:#FFF3B0;border-color:#D9B800;margin:0 10px">istruzione</span>+<span class=pill style="position:static;display:inline-block;background:#CFE8FA;border-color:#3B8FD0;margin:0 10px">reddito</span>=<span class=pill style="position:static;display:inline-block;background:#FFD9C2;border-color:#E8873F;margin:0 10px">ISU</span></div>`);
},draw(t,B){
 const st=[B[1],B[2],B[4]];
 for(let i=0;i<3;i++){const a=st[i];R('c'+i,a,t,50,.7);R('h'+i,a+.3,t,30);R('g'+i,a+.6,t,30,.8,.2);R('t'+i,a+1.4,t,20)}
 R('isu',B[5]+3.0,t,30);
}};
// ---------- GLOSSARIO ----------
SC.GL={init(sp){
 sp.terms=sp.segs.map(s=>s[2].split(':')[0]).slice(1);
 add('big',`<div class=t style="left:60px;top:300px;width:1800px;font-family:BG;font-weight:800;font-size:110px;color:#2060AF"></div>`);
 sp.terms.forEach((x,i)=>add('k'+i,`<div class=pill style="left:${60+(i%7)*258}px;top:${700+Math.floor(i/7)*90}px;width:240px;height:76px;font-size:24px;line-height:1.05;padding:8px 6px;background:#fff;border-color:#dfe5ef;display:flex;align-items:center;justify-content:center">${x}</div>`));
},draw(t,B){const sp=SP;let cur=-1;for(let i=1;i<B.length;i++)if(t>=B[i])cur=i-1;
 const b=els.big;b.firstElementChild?0:0;b.style.opacity=cur>=0?1:0;b.textContent=cur>=0?sp.terms[cur]:'';
 const a=cur>=0?B[cur+1]:0;b.style.transform=`translateY(${(1-EB((t-a)/.5))*40}px)`;
 sp.terms.forEach((x,i)=>{const e=els['k'+i];e.style.opacity=t>B[i+1]?1:0;e.style.borderColor=(i==cur)?'#FFE600':'#dfe5ef';e.style.borderWidth=(i==cur)?'6px':'4px';e.style.background=(i==cur)?'#FFFEF0':'#fff'})
}};
// ---------- COMPITI ----------
SC.CP={init(sp){
 sp.items=sp.segs.map(s=>s[2]);
 add('card',`<div class=card style="left:120px;top:250px;width:1680px;height:560px;border:8px solid #FFE600;display:flex;align-items:center;font-size:44px;font-weight:600;line-height:1.3;text-align:left;padding:36px 60px"><div></div></div>`);
 add('num',`<div class=t style="left:120px;top:160px;width:600px;text-align:left;font-family:BG;font-weight:800;font-size:56px;color:#2060AF"></div>`);
 document.getElementById('cap').style.display='none';
},draw(t,B){const sp=SP;let cur=0;for(let i=0;i<B.length;i++)if(t>=B[i])cur=i;
 const txt=sp.items[cur].replace(/^Compiti\.\s*/,'').replace(/^Compito \w+\.\s*/,'');
 const lab=cur==0?'Compito 1':(cur<=3?'Compito '+(cur+1):'');
 els.card.firstElementChild.textContent=txt;els.num.textContent=cur>=1?lab:'';
 if(cur==0){els.card.firstElementChild.textContent=sp.items[0].replace(/^Compiti\.\s*Compito uno\.\s*/,'');els.num.textContent='Compito 1'}
 const a=B[cur];const v=EB((t-a)/.5);els.card.style.opacity=Math.min(1,E((t-a)/.3));els.card.style.transform=`translateY(${(1-v)*40}px)`;els.num.style.opacity=els.card.style.opacity;
 if(cur==sp.items.length-1){els.num.textContent=''}
}};
