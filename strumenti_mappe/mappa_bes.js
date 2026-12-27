#!/usr/bin/env node
// Disegno vettoriale delle mappe del docente (CLAUDE.md §6): stessa struttura, stesse parole, colori BES, legenda in alto a destra.
// Uso: node mappa_bes.js mappa.json cartella_uscita
// Uscite: full.png (1920x1080, mappa intera), passo_NN.png (ramo per ramo, riquadro acceso in giallo), mappa.svg, mappa.html,
//         mappa_pagina.pdf (A4 orizzontale), controllo.json (misure, sovrapposizioni, dimensione minima dei caratteri)
// mappa.json:
// { "titolo_mappa": "Domanda del docente", "carattere": 34,
//   "box": [ {"id":"c","x":600,"y":60,"w":720,"col":"pesca","titolo":"Testo","righe":[{"t":"voce","l":0},{"t":"sotto-voce","l":1}],
//             "padre":null,"da":"giu","a":"su","ordine":0} , ...],
//   "frecce_extra": [] }
// - x,y = angolo in alto a sinistra; l'altezza si calcola dal testo (card alte quanto il loro testo)
// - col: pesca (concetto centrale) | celeste (date, sequenze) | paglierino (parole chiave) | menta (esempi, opere) | lilla (conseguenze)
// - righe: l=0 voce normale (con pallino), l=1 sotto-voce (rientrata), l=-1 intestazione senza pallino
// - padre: id del box da cui parte la freccia; da/a: lato di uscita e di arrivo: su|giu|sx|dx (default giu -> su)
// - ordine: ordine di comparsa nel video (0,1,2,...), uguale all'ordine in cui la voce legge i riquadri
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const QUI = __dirname;
const FONT = path.join(QUI, '..', 'kit', 'caratteri');
const COL = { pesca: '#FFD9B8', celeste: '#CFE8FA', paglierino: '#FFF3B0', menta: '#CDEFD8', lilla: '#E3D5F5' };
const BORDO = { pesca: '#E8893A', celeste: '#3E8FD0', paglierino: '#D9B800', menta: '#35A869', lilla: '#8A5CC8' };
const LEG = [['pesca', 'Concetto centrale'], ['celeste', 'Date e sequenze'], ['paglierino', 'Parole chiave'], ['menta', 'Esempi e opere'], ['lilla', 'Conseguenze']];
const NOTTE = '#0B1530', BLU = '#2060AF', GIALLO = '#FFE600';

function css(fs_) {
  const f = (fam, file, w) => `@font-face{font-family:'${fam}';src:url('file://${path.join(FONT, file)}');font-weight:${w}}`;
  return [f('Bricolage Grotesque', 'BricolageGrotesque-ExtraBold.ttf', 800), f('Figtree', 'Figtree-Regular.ttf', 400),
    f('Figtree', 'Figtree-SemiBold.ttf', 600), f('Figtree', 'Figtree-Bold.ttf', 700)].join('\n') + `
*{box-sizing:border-box;margin:0;padding:0}
body{width:1920px;height:1080px;background:#fff;font-family:'Figtree',sans-serif;color:${NOTTE};position:relative;overflow:hidden}
.b{position:absolute;border:5px solid;border-radius:22px;padding:10px 16px;box-shadow:0 8px 18px rgba(60,70,90,.18);font-size:${fs_}px;line-height:1.16}
.b h{display:block;font-family:'Bricolage Grotesque',sans-serif;font-weight:800;font-size:${fs_}px;line-height:1.15;color:${NOTTE}}
.b .r{font-weight:600;display:block;padding-left:0;margin-top:2px}
.b .r.l0{padding-left:26px;text-indent:-26px}
.b .r.l0:before{content:'•';display:inline-block;width:26px;text-indent:0;text-align:center;color:${BLU}}
.b .r.l1{padding-left:64px;text-indent:-28px;font-weight:400}
.b .r.l1:before{content:'–';display:inline-block;width:28px;text-indent:0}
.b .r.lp{font-weight:600;padding-left:0}
.b .r.lh{font-weight:700;color:${BLU}}
.b .cols{column-gap:30px;column-fill:balance}.b .g{break-inside:avoid;display:block}.b .g.nc{break-before:column}
.b.on{background:${GIALLO}!important;border-color:${NOTTE}!important}
.tit{position:absolute;left:40px;top:22px;font-family:'Bricolage Grotesque',sans-serif;font-weight:800;color:${BLU};line-height:1.1}
.leg{position:absolute;right:36px;top:22px;font-size:34px;font-weight:600;line-height:1;display:grid;grid-template-columns:auto auto;column-gap:36px}
.leg div{display:flex;align-items:center;margin-bottom:9px}.leg i{display:inline-block;width:46px;height:32px;border:4px solid;border-radius:9px;margin-right:14px}
svg.fr{position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none}`;
}

function htmlMappa(d, passo) { // passo = null (tutta) | k (visibili ordine<=k, acceso ordine==k)
  const fs_ = d.carattere || 34;
  const bx = d.box;
  const vis = b => passo === null || (b.ordine ?? 0) <= passo;
  const on = b => passo !== null && (b.ordine ?? 0) === passo;
  let h = `<!doctype html><html><head><meta charset="utf-8"><style>${css(fs_)}</style></head><body>`;
  h += `<div class="tit" id="tit" style="font-size:${d.corpo_titolo || 44}px;max-width:${d.larg_titolo || 1100}px">${esc(d.titolo_mappa || '')}</div>`;
  h += `<div class="leg">` + LEG.map(([c, t]) => `<div><i style="background:${COL[c]};border-color:${BORDO[c]}"></i>${t}</div>`).join('') + `</div>`;
  h += `<svg class="fr" id="fr"></svg>`;
  for (const b of bx) {
    // gruppi: ogni intestazione (l=-1) apre un gruppo che non si spezza tra colonne; "nc":true su un'intestazione forza una nuova colonna
    const gr = []; for (const r of (b.righe || [])) { if (r.l === -1 || !gr.length) gr.push({ nc: !!r.nc, rr: [] }); gr[gr.length - 1].rr.push(r); }
    const righe = `<div class="cols" style="column-count:${b.colonne || 1}">` + gr.map(g => `<div class="g${g.nc ? ' nc' : ''}">` +
      g.rr.map(r => `<span class="r ${r.l === 1 ? 'l1' : r.l === -1 ? 'lh' : r.l === -2 ? 'lp' : 'l0'}">${esc(r.t)}</span>`).join('') + `</div>`).join('') + `</div>`;
    h += `<div class="b${on(b) ? ' on' : ''}" id="b_${b.id}" data-o="${b.ordine ?? 0}" style="${vis(b) ? '' : 'visibility:hidden;'}left:${b.x || 0}px;top:${b.y || 0}px;${b.w ? 'width:' + b.w + 'px;' : 'width:max-content;'}background:${COL[b.col]};border-color:${BORDO[b.col]}">` +
      (b.titolo ? `<h>${esc(b.titolo)}</h>` : '') + righe + `</div>`;
  }
  return h + `</body></html>`;
}
function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }

// disegna le frecce in base ai rettangoli misurati (gomito ortogonale, punta piena, blu notte)
const SCRIVI_FRECCE = (arg) => {
  const box = arg.box, visIds = arg.vis;
  // posizionamento: cx (centro x) | cx_di (centrato sotto un altro box, + dx) | x ; y | sotto:{id,gap}; larghezza automatica se manca w
  const E = id => document.getElementById('b_' + id);
  for (const b of box) { const e = E(b.id); if (!e) continue;
    if (b.cx_di) { const r = E(b.cx_di).getBoundingClientRect(); e.style.left = (r.left + r.width / 2 - e.offsetWidth / 2 + (b.dx || 0)) + 'px'; }
    else if (b.cx !== undefined) e.style.left = (b.cx - e.offsetWidth / 2) + 'px';
    else if (b.dopo) { const r = E(b.dopo.id).getBoundingClientRect(); e.style.left = (r.right + (b.dopo.gap || 40)) + 'px'; }
    if (b.sotto) { const r = E(b.sotto.id).getBoundingClientRect(); e.style.top = (r.bottom + (b.sotto.gap || 40)) + 'px'; }
    if (b.allinea_y) { const r = E(b.allinea_y).getBoundingClientRect(); e.style.top = r.top + 'px'; } }
  const R = {}; for (const b of box) { const e = document.getElementById('b_' + b.id); if (e) { const r = e.getBoundingClientRect(); R[b.id] = { x: r.left, y: r.top, w: r.width, h: r.height }; } }
  const pt = (r, lato) => lato === 'su' ? [r.x + r.w / 2, r.y] : lato === 'giu' ? [r.x + r.w / 2, r.y + r.h] : lato === 'sx' ? [r.x, r.y + r.h / 2] : [r.x + r.w, r.y + r.h / 2];
  let s = '<defs><marker id="ar" markerWidth="20" markerHeight="20" refX="14" refY="10" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,0 L20,10 L0,20 z" fill="#0B1530"/></marker></defs>';
  for (const b of box) {
    if (!b.padre || !R[b.id] || !R[b.padre] || !visIds.includes(b.id)) continue;
    const da = b.da || 'giu', a = b.a || 'su';
    const [x1, y1] = pt(R[b.padre], da), [x2, y2] = pt(R[b.id], a);
    let p;
    if (da === 'giu' && a === 'su') { const ym = b.ym !== undefined ? b.ym : y1 + (y2 - y1) / 2; p = `M${x1},${y1} L${x1},${ym} L${x2},${ym} L${x2},${y2}`; }
    else if ((da === 'dx' || da === 'sx') && (a === 'sx' || a === 'dx')) { const xm = x1 + (x2 - x1) / 2; p = `M${x1},${y1} L${xm},${y1} L${xm},${y2} L${x2},${y2}`; }
    else if (da === 'giu' || da === 'su') p = `M${x1},${y1} L${x1},${y2} L${x2},${y2}`;
    else p = `M${x1},${y1} L${x2},${y1} L${x2},${y2}`;
    s += `<path d="${p}" fill="none" stroke="#0B1530" stroke-width="5" stroke-linejoin="round" marker-end="url(#ar)"/>`;
  }
  document.getElementById('fr').innerHTML = s;
  return R;
};

(async () => {
  const [, , jf, out] = process.argv;
  const d = JSON.parse(fs.readFileSync(jf, 'utf8'));
  fs.mkdirSync(out, { recursive: true });
  const br = await chromium.launch();
  const pg = await br.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  const ctrl = { file: jf, carattere_px: d.carattere || 34, problemi: [], box: {} };
  // misura (mappa intera): l'altezza di ogni box segue il testo
  await pg.setContent(htmlMappa(d, null)); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(300);
  const R = await pg.evaluate(SCRIVI_FRECCE, { box: d.box, vis: d.box.map(b => b.id) });
  ctrl.box = R;
  const ids = Object.keys(R);
  for (const id of ids) {
    const r = R[id];
    if (r.x < 0 || r.y < 0 || r.x + r.w > 1920 || r.y + r.h > 1080) ctrl.problemi.push(`fuori schermo: ${id}`);
    for (const j of ids) if (j > id) { const q = R[j]; if (r.x < q.x + q.w && q.x < r.x + r.w && r.y < q.y + q.h && q.y < r.y + r.h) ctrl.problemi.push(`sovrapposti: ${id} / ${j}`); }
  }
  // legenda e titolo non devono toccare i box
  const lg = await pg.evaluate(() => { const r = document.querySelector('.leg').getBoundingClientRect(), t = document.getElementById('tit').getBoundingClientRect(); return { leg: [r.left, r.top, r.right, r.bottom], tit: [t.left, t.top, t.right, t.bottom] }; });
  for (const id of ids) { const r = R[id];
    for (const [n, q] of Object.entries(lg)) if (r.x < q[2] && q[0] < r.x + r.w && r.y < q[3] && q[1] < r.y + r.h) ctrl.problemi.push(`tocca ${n}: ${id}`); }
  const dim = await pg.evaluate(() => [...document.querySelectorAll('.b,.b *,.tit,.leg,.leg div')].map(e => parseFloat(getComputedStyle(e).fontSize)).filter(x => x));
  ctrl.carattere_min_px = Math.min(...dim);
  if (ctrl.carattere_min_px < 34) ctrl.problemi.push('carattere sotto 34 px');
  // le frecce si ridisegnano dopo ogni setContent (stesso layout: coordinate assolute)
  await pg.screenshot({ path: path.join(out, 'full.png') });
  fs.writeFileSync(path.join(out, 'mappa.html'), htmlMappa(d, null));
  // SVG semplice (testo vero) per riuso vettoriale
  let svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080"><rect width="1920" height="1080" fill="#fff"/>`;
  svg += `<text x="40" y="${22 + (d.corpo_titolo || 44)}" font-family="Bricolage Grotesque" font-weight="800" font-size="${d.corpo_titolo || 44}" fill="${BLU}">${esc(d.titolo_mappa || '')}</text>`;
  fs.writeFileSync(path.join(out, 'mappa.svg'), svg + '</svg>');
  // PDF A4 orizzontale (pagina intera, testo vero)
  await pg.pdf({ path: path.join(out, 'mappa_pagina.pdf'), width: '1920px', height: '1080px', printBackground: true, pageRanges: '1' });
  // passi ramo per ramo
  const ord = [...new Set(d.box.map(b => b.ordine ?? 0))].sort((a, b) => a - b);
  ctrl.passi = ord.length;
  for (const k of ord) {
    await pg.setContent(htmlMappa(d, k)); await pg.evaluate(() => document.fonts.ready);
    // le frecce dei box visibili, con i rettangoli della mappa intera (stesso posto)
    await pg.evaluate(SCRIVI_FRECCE, { box: d.box, vis: d.box.filter(b => (b.ordine ?? 0) <= k).map(b => b.id) });
    await pg.screenshot({ path: path.join(out, `passo_${String(k).padStart(2, '0')}.png`) });
  }
  fs.writeFileSync(path.join(out, 'controllo.json'), JSON.stringify(ctrl, null, 1));
  console.log(ctrl.problemi.length ? 'PROBLEMI: ' + ctrl.problemi.join('; ') : 'OK senza problemi', '| passi:', ord.length, '| carattere min', ctrl.carattere_min_px);
  await br.close();
})();
