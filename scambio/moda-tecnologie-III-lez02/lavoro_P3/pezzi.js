const {chromium}=require('playwright');const fs=require('fs');
const T=JSON.parse(fs.readFileSync('titles_P3.json'));
const MAT="Tecnologie dei materiali e dei processi produttivi e organizzativi della moda";
const O='../p3/pz/';fs.mkdirSync(O,{recursive:true});

const FACTS={
C1:["La sgranatrice moderna risale all'invenzione di Eli Whitney del 1794.","La gramolatrice ha due rulli che separano la parte fibrosa da quella legnosa di lino e canapa.","Dopo ogni lavorazione le fibre sono compresse e imballate per occupare meno spazio."],
C2:["Alla luce di Wood la lana emette una luce azzurrognola poco intensa.","Il cotone emette una luce bianco-viola intensa.","Le fibre vanno su un cartoncino nero e non devono essere già tinte."],
C3:["La salute è un diritto fondamentale: Costituzione, articolo 32.","Il D.Lgs. 81 del 2008 è il testo unico sulla sicurezza (TUSL).","Formazione e informazione riducono errori e infortuni."],
C4:["Sostanza: un singolo elemento chimico. Miscela: due o più sostanze.","Prodotto: una miscela con un proprio nome commerciale.","Etichetta: simboli, frasi H di pericolo e frasi P di prudenza."],
C5:["Il Sea Island, coltivato nelle Barbados, è considerato il miglior cotone.","Un tessuto dichiarato cashmere 100% è risultato 89% cashmere e 11% lana.","Tolleranza legale: più o meno 3%."]};
const RIP={
C1:["Scopinatrice: strofina i bozzoli con una spazzola per trovare i capi delle bave.","Sgranatrice o ginnatrice: separa la fibra di cotone dai semi.","Gramolatrice: separa la parte fibrosa da quella legnosa di lino e canapa.","Prima della filatura: balla, apriballe, pulitrice, battitrice, fiocco mischiato.","Apriballe: un nastro con punte d'acciaio raschia la balla."],
C2:["Analisi dirette: microscopio, combustione, dissoluzione, reattivo di Schweitzer, prove tintoriali, luce di Wood.","Combustione: i vapori si verificano con la cartina di tornasole inumidita.","Dissoluzione: acetone, acido acetico glaciale, nitrobenzene, potassa caustica al 10%.","Reattivo di Schweitzer: scioglie la lana, non la seta e le fibre vegetali.","Seta nel rosso di rutenio: rossa se grezza, rosa se cotta, gialla se caricata."],
C3:["Costituzione, articolo 32: la salute è un diritto fondamentale.","Codice Civile, articolo 2087: l'imprenditore tutela l'integrità fisica e morale dei lavoratori.","Testo unico: D.Lgs. 81 del 2008, detto TUSL.","Informazione, formazione e addestramento sono obbligatori.","Carrelli elevatori: solo personale autorizzato e addestrato."],
C4:["Sostanza, miscela, prodotto: elemento, soluzione, miscela con nome commerciale.","Prodotti pericolosi: infiammabili, comburenti, esplosivi, nocivi, tossici, corrosivi, irritanti.","Etichetta CE 1272/2008: simboli, frasi H di pericolo, frasi P di prudenza.","In laboratorio: cappa aspirante, guanti, camice, occhiali; niente cibo né bevande.","Ebollizione: acetone 56 °C, acido acetico glaciale 116 °C, nitrobenzene 210 °C."],
C5:["Fibre animali: lana, alpaca, cashmere, mohair, yak, angora, seta.","Ciclo della lana: tosatura, cernita, battitura, lavaggio, asciugatura.","Seta: fibra semicontinua, leggera, traspirante e isolante.","Cotoni di pregio: Sea Island e Giza 45.","Etichetta: la composizione si verifica in laboratorio, tolleranza ± 3%."]};
const ARGS=['C1','C2','C3','C4','C5'];
const base=`*{margin:0;box-sizing:border-box}body{width:1920px;height:1080px;position:relative;overflow:hidden;font-family:'Figtree'}
#foot{position:absolute;left:80px;bottom:26px;font-weight:700;font-size:22px}
.dark{background:radial-gradient(ellipse at 30% 20%,#173a82 0%,#0B1530 60%);color:#fff}.dark #foot{color:#8FA2CF}
.white{background:#fff;color:#0B1530}.tr{background:transparent;color:#0B1530}.tr #foot{color:#5B6580}.white #foot{color:#5B6580}
h1{font-family:'Bricolage Grotesque';font-weight:800}
.lab{font-weight:700;font-size:34px;letter-spacing:4px;color:#FFE600;text-transform:uppercase}`;
function wrap(cls,body,css=''){return `<html><head><style>${base}${css}</style></head><body class="${cls}">${body}<div id="foot">${MAT}</div></body></html>`}
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
(async()=>{const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1920,height:1080}});
const shot=async(h,f,omit)=>{await pg.setContent(h);await pg.screenshot({path:O+f,omitBackground:!!omit});};
// ANIM schede
const anCss=`.pill{position:absolute;left:80px;top:60px;background:#FFE600;color:#0B1530;font-weight:800;font-size:36px;padding:10px 26px;border-radius:40px}
h1.t{position:absolute;left:80px;top:140px;font-size:60px;color:#2060AF;width:1700px}
.f{position:absolute;left:1130px;width:710px;font-size:40px;line-height:1.3;padding:22px 28px 22px 52px;border:5px solid #E3E8F2;border-radius:18px;background:#fff;box-shadow:0 8px 22px rgba(60,70,90,.13)}
.f.on{border-color:#FFE600;box-shadow:0 0 0 6px rgba(255,230,0,.35),0 8px 22px rgba(60,70,90,.16)}
.f .d{position:absolute;left:20px;top:34px;width:18px;height:18px;border-radius:50%;background:#FFE600;border:2px solid #0B1530}`;
for(const k of ARGS){
 // fondo (senza immagine) + 3 stati fatti con card
 const tops=[260,500,740];
 for(let s=0;s<=3;s++){
  const cards=FACTS[k].map((t,i)=>i<=s-1?`<div class="f${i===s-1?' on':''}" style="top:${tops[i]}px"><div class="d"></div>${esc(t)}</div>`:'').join('');
  await shot(wrap('tr',`<div class="pill">Lo sapevi?</div><h1 class="t">${T[k]}</h1>${cards}`,anCss),`AN_${k}_${s}.png`,true);
 }
 // sfondo bianco per zoompan
 await shot(wrap('white',`<div class="pill">Lo sapevi?</div><h1 class="t">${T[k]}</h1>`,anCss),`ANbg_${k}.png`);
}
// PILLOLE
const pCss=`.pw{position:absolute;left:160px;top:200px;width:1600px}
.l{font-size:42px;line-height:1.3;padding:16px 26px 16px 56px;border:4px solid rgba(255,255,255,.18);border-radius:16px;margin-bottom:16px;position:relative;opacity:.5}
.l.on{opacity:1;border-color:#FFE600;background:rgba(255,230,0,.08)}.l.done{opacity:.9}
.l .d{position:absolute;left:22px;top:30px;width:16px;height:16px;border-radius:50%;background:#FFE600}
h1.t{position:absolute;left:160px;top:100px;font-size:64px}`;
for(const k of ARGS){const L=RIP[k];
 for(let j=0;j<=L.length+1;j++){const s=j-1;
  const rows=L.map((t,i)=>i<=s?`<div class="l${i===s?' on':' done'}"><div class="d"></div>${esc(t)}</div>`:'').join('');
  await shot(wrap('dark',`<div class="lab" style="position:absolute;left:160px;top:56px">Ripasso</div><h1 class="t" style="top:96px">${T[k]}</h1><div class="pw" style="top:230px">${rows}</div>`,pCss),`P_${k}_${j}.png`);
 }}
await br.close();})();
