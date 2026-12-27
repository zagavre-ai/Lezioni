const {chromium}=require('playwright');const fs=require('fs');
const MAT="Tecnologie dei materiali e dei processi produttivi e organizzativi della moda";
const O='../p3/pz/';
const C=JSON.parse(fs.readFileSync('../p3/compiti.json'));
const GL=[
["Cellulosa","il polimero che costituisce la parete cellulare di tutte le fibre vegetali"],
["Linter","le fibre di cotone più corte, aderenti al seme"],
["Mercerizzazione","il trattamento del cotone con soda caustica che dà una lucentezza serica"],
["Sanforizzazione","il trattamento con acqua e vapore sotto pressione che riduce il restringimento a circa l'1%"],
["Man-made","le fibre che non esistono in natura, realizzate dall'uomo con procedimenti chimici"],
["Filiera","l'elemento metallico con fori da cui passa il polimero fluido"],
["Fiocco","una fibra tessile di lunghezza limitata, ma adatta alla filatura"],
["Rayon","il nome che nel 1924 sostituì «seta artificiale»"],
["Apriballe","la macchina con un nastro a punte d'acciaio che raschia la balla di fibre"],
["Reattivo di Schweitzer","solfato di rame al 10% con ammoniaca concentrata: scioglie la lana, non la seta e le fibre vegetali"],
["Luce di Wood","raggi ultravioletti che fanno emettere alle fibre una luce di colore diverso"],
["Sostanza, miscela, prodotto","un elemento chimico; una soluzione di due o più sostanze; una miscela con nome commerciale"],
["Frasi H e frasi P","le H indicano il pericolo, le P danno i consigli di prudenza"]];
const GG=[[0,1,2,3],[4,5,6,7],[8,9,10],[11,12]];
const RF=[["Prima parte: le fibre vegetali",["Seme, fusto, foglia e frutto: molta cellulosa. La principale è il cotone.","Il lino viene dal fusto: il lino giallo è il più pregiato.","La canapa è la più traspirante ed è imputrescibile.","Il sisal è la più resistente, il kapok la più leggera.","Nuove fibre vegetali: ananas e bambù."]],
["Seconda parte: le fibre man-made",["Artificiali o sintetiche: il primo brevetto è del 1884.","Cellulosiche: viscosa, acetato, triacetato, cupro, modal, lyocell.","Minori: proteiche, alginiche, poliisopreniche; poi le fibre minerali.","Sintetiche: da petrolio, carbone e gas naturale.","Innovazioni: scarti alimentari, come soia, arancia, crostacei."]],
["Terza parte: macchine, analisi, sicurezza",["Le macchine preparano le fibre alla filatura.","Analisi: microscopio, combustione, reattivi, luce di Wood.","La sicurezza sul lavoro è un diritto: Costituzione e D.Lgs. 81 del 2008.","In laboratorio si legge sempre l'etichetta.","Cashmere «puro» può essere in mischia con la lana: tolleranza ± 3%."]]];
const base=`*{margin:0;box-sizing:border-box}body{width:1920px;height:1080px;position:relative;overflow:hidden;font-family:'Figtree';background:radial-gradient(ellipse at 30% 20%,#173a82 0%,#0B1530 60%);color:#fff}
#foot{position:absolute;left:80px;bottom:26px;font-weight:700;font-size:22px;color:#8FA2CF}
h1{font-family:'Bricolage Grotesque';font-weight:800}
.lab{font-weight:700;font-size:34px;letter-spacing:4px;color:#FFE600;text-transform:uppercase;position:absolute;left:160px;top:56px}
h1.t{position:absolute;left:160px;top:96px;font-size:64px}
.pw{position:absolute;left:160px;top:230px;width:1600px}
.l{font-size:42px;line-height:1.3;padding:16px 26px 16px 56px;border:4px solid rgba(255,255,255,.18);border-radius:16px;margin-bottom:16px;position:relative;opacity:.5}
.l.on{opacity:1;border-color:#FFE600;background:rgba(255,230,0,.08)}.l.done{opacity:.9}
.l .d{position:absolute;left:22px;top:30px;width:16px;height:16px;border-radius:50%;background:#FFE600}
.l b{color:#FFE600}`;
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
const wrap=(b)=>`<html><head><style>${base}</style></head><body>${b}<div id="foot">${MAT}</div></body></html>`;
(async()=>{const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1920,height:1080}});
const shot=async(h,f)=>{await pg.setContent(h);await pg.screenshot({path:O+f});};
// glossario
await shot(wrap(`<div class="lab">Glossario</div><h1 class="t" style="top:300px;font-size:110px">Le parole della lezione</h1>`),'GL_0.png');
let n=1;
for(const g of GG){for(let s=0;s<g.length;s++){
 const rows=g.map((i,j)=>j<=s?`<div class="l${j===s?' on':' done'}"><div class="d"></div><b>${esc(GL[i][0])}</b>: ${esc(GL[i][1])}</div>`:'').join('');
 await shot(wrap(`<div class="lab">Glossario</div><h1 class="t">Le parole della lezione</h1><div class="pw">${rows}</div>`),`GL_${n++}.png`);}}
// ripasso finale
await shot(wrap(`<div class="lab">Ripasso finale</div><h1 class="t" style="top:300px;font-size:110px">Argomento per argomento</h1>`),'RF_0.png');
n=1;for(const [t,L] of RF){for(let s=0;s<L.length;s++){
 const rows=L.map((x,j)=>j<=s?`<div class="l${j===s?' on':' done'}"><div class="d"></div>${esc(x)}</div>`:'').join('');
 await shot(wrap(`<div class="lab">Ripasso finale</div><h1 class="t">${esc(t)}</h1><div class="pw">${rows}</div>`),`RF_${n++}.png`);}}
// verifica
await shot(wrap(`<div class="lab" style="top:300px;left:160px;font-size:38px">Verifica finale</div><h1 style="position:absolute;left:160px;top:370px;font-size:112px">Mettiti alla prova</h1><div style="position:absolute;left:160px;top:560px;font-size:42px;font-weight:600;color:#C9D6F2">Per superarla serve almeno l'80% di risposte corrette</div><div style="position:absolute;left:160px;bottom:140px;width:240px;height:10px;background:#FFE600;border-radius:5px"></div>`),'VER.png');
// compiti
await shot(wrap(`<div class="lab" style="top:360px;font-size:38px">Per te</div><h1 style="position:absolute;left:160px;top:430px;font-size:150px">Compiti</h1><div style="position:absolute;left:160px;bottom:140px;width:240px;height:10px;background:#FFE600;border-radius:5px"></div>`),'CI.png');
const E=C.esercizi;
for(let i=0;i<E.length;i++){
 await shot(wrap(`<div class="lab">Compito ${i+1} di ${E.length}</div><div class="pw" style="top:200px"><div class="l on" style="font-size:46px;line-height:1.35;padding:30px 40px 30px 66px"><div class="d" style="top:44px"></div>${esc(E[i].testo)}</div></div>`),`CP_${i+1}.png`);}
await shot(wrap(`<div class="lab">Compiti</div><div class="pw" style="top:300px"><div class="l on" style="font-size:56px;line-height:1.35;padding:40px 50px 40px 76px"><div class="d" style="top:58px"></div>Svolgi i compiti qui sotto e premi «Consegna»: arrivano al docente nel tuo quaderno dei compiti.</div></div>`),'CP_F.png');
await br.close();})();
