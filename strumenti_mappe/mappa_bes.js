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
// - colonne: n (opz.) righe su n colonne, gruppi intestazione+voci non spezzati; via_x / via_y: gomito della freccia a quella coordinata; "compatto":true (radice) = interlinea stretta
// - ordine: ordine di comparsa nel video (0,1,2,...), uguale all'ordine in cui la voce legge i riquadri
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const QUI = __dirname;
const FONT = path.join(QUI, '..', 'kit', 'caratteri');
const COL = { pesca: '#FFD9B8', celeste: '#CFE8FA', paglierino: '#FFF3B0', menta: '#CDEFD8', lilla: '#E3D5F5' };
const BORDO = { pesca: '#E8893A', celeste: '#3E8FD0', paglierino: '#D9B800', menta: '#35A869', lilla: '#8A5CC8' };
const LEG = [['pesca', 'Concetto centrale'], ['celeste', 'Date e sequenze'], ['paglierino', 'Parole chiave'], ['menta', 'Esempi e opere'], ['lilla', 'Conseguenze']];
const NOTTE = '#0B1530', BLU = '#2060AF', GIALLO = '#FFE600';

function css(fs_, cp) {
  const f = (fam, file, w) => `@font-face{font-family:'${fam}';src:url('file://${path.join(FONT, file)}');font-weight:${w}}`;
  return [f('Bricolage Grotesque', 'BricolageGrotesque-ExtraBold.ttf', 800), f('Figtree', 'Figtree-Regular.ttf', 400),
    f('Figtree', 'Figtree-SemiBold.ttf', 600), f('Figtree', 'Figtree-Bold.ttf', 700)].join('\n') + `
*{box-sizing:border-box;margin:0;padding:0}
body{width:1920px;height:1080px;background:#fff;font-family:'Figtree',sans-serif;color:${NOTTE};position:relative;overflow:hidden}
.b{position:absolute;border:5px solid;border-radius:22px;padding:${cp?8:12}px 22px;box-shadow:0 8px 18px rgba(60,70,90,.18);font-size:${fs_}px;line-height:${cp?1.16:1.22}}
.b .g{break-inside:avoid;page-break-inside:avoid}
.b h{display:block;font-family:'Bricolage Grotesque',sans-serif;font-weight:800;font-size:${fs_}px;line-height:1.15;color:${NOTTE}}
.b .r{font-weight:600;display:block;padding-left:0;margin-top:${cp?2:5}px}
.b .r.l0{padding-left:30px;text-indent:-30px}
.b .r.l0:before{content:'•';display:inline-block;width:30px;text-indent:0;text-align:center;color:${BLU}}
.b .r.l1{padding-left:64px;text-indent:-28px;font-weight:400}
.b .r.l1:before{content:'–';display:inline-block;width:28px;text-indent:0}
.b .r.lh{font-weight:700;color:${BLU}}
.b.on{background:${GIALLO}!important;border-color:${NOTTE}!important}
.tit{position:absolute;left:40px;top:22px;font-family:'Bricolage Grotesque',sans-serif;font-weight:800;color:${BLU};line-height:1.1}
.leg{position:absolute;right:36px;top:26px;font-size:34px;font-weight:600;line-height:1}
.leg div{display:flex;align-items:center;margin-bottom:9px}.leg i{display:inline-block;width:46px;height:32px;border:4px solid;border-radius:9px;margin-right:14px}
svg.fr{position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none}`;
}

function htmlMappa(d, passo) { // passo = null (tutta) | k (visibili ordine<=k, acceso ordine==k)
  const fs_ = d.carattere || 34;
  const bx = d.box;
  const vis = b => passo === null || (b.ordine ?? 0) <= passo;
  const on = b => passo !== null && (b.ordine ?? 0) === passo;
  let h = `<!doctype html><html><head><meta charset="utf-8"><style>${css(fs_, d.compatto)}</style></head><body>`;
  h += `<div class="tit" id="tit" style="font-size:${d.corpo_titolo || 44}px;max-width:${d.larg_titolo || 1100}px">${esc(d.titolo_mappa || '')}</div>`;
  h += `<div class="leg">` + LEG.map(([c, t]) => `<div><i style="background:${COL[c]};border-color:${BORDO[c]}"></i>${t}</div>`).join('') + `</div>`;
  h += `<svg class="fr" id="fr"></svg>`;
  for (const b of bx) {
    if (!vis(b)) continue;
    const rr = (b.righe || []).map(r => `<span class="r ${r.l === 1 ? 'l1' : r.l === -1 ? 'lh' : 'l0'}">${esc(r.t)}</span>`);
    let righe;
    if ((b.colonne || 1) > 1) { // gruppi (intestazione + voci) mai spezzati tra colonne
      const gr = [], tt = []; (b.righe || []).forEach((r, i) => { if (r.l === -1 || !gr.length || !tt[tt.length - 1]) { gr.push([]); tt.push(r.l === -1); } gr[gr.length - 1].push(rr[i]); });
      righe = `<div style="column-count:${b.colonne};column-gap:${b.gap_col || 40}px">` + gr.map(g => `<div class="g">${g.join('')}</div>`).join('') + `</div>`;
    } else righe = rr.join('');
    h += `<div class="b${on(b) ? ' on' : ''}" id="b_${b.id}" data-o="${b.ordine ?? 0}" style="left:${b.x}px;top:${b.y}px;width:${b.w}px;background:${COL[b.col]};border-color:${BORDO[b.col]}">` +
      (b.titolo ? `<h>${esc(b.titolo)}</h>` : '') + righe + `</div>`;
  }
  return h + `</body></html>`;
}
function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }

// disegna le frecce in base ai rettangoli misurati (gomito ortogonale, punta piena, blu notte)
const SCRIVI_FRECCE = (box) => {
  const R = {}; for (const b of box) { const e = document.getElementById('b_' + b.id); if (e) { const r = e.getBoundingClientRect(); R[b.id] = { x: r.left, y: r.top, w: r.width, h: r.height }; } }
  const pt = (r, lato) => lato === 'su' ? [r.x + r.w / 2, r.y] : lato === 'giu' ? [r.x + r.w / 2, r.y + r.h] : lato === 'sx' ? [r.x, r.y + r.h / 2] : [r.x + r.w, r.y + r.h / 2];
  let s = '<defs><marker id="ar" markerWidth="12" markerHeight="12" refX="9" refY="6" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,0 L12,6 L0,12 z" fill="#0B1530"/></marker></defs>';
  for (const b of box) {
    if (!b.padre || !R[b.id] || !R[b.padre]) continue;
    const da = b.da || 'giu', a = b.a || 'su';
    const [x1, y1] = pt(R[b.padre], da), [x2, y2] = pt(R[b.id], a);
    let p;
    if (b.via_x !== undefined) p = `M${x1},${y1} L${b.via_x},${y1} L${b.via_x},${y2} L${x2},${y2}`;
    else if (b.via_y !== undefined) p = `M${x1},${y1} L${x1},${b.via_y} L${x2},${b.via_y} L${x2},${y2}`;
    else if (da === 'giu' && a === 'su') { const ym = y1 + (y2 - y1) / 2; p = `M${x1},${y1} L${x1},${ym} L${x2},${ym} L${x2},${y2}`; }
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
  const R = await pg.evaluate(SCRIVI_FRECCE, d.box);
  ctrl.box = R;
  const ids = Object.keys(R);
  for (const id of ids) {
    const r = R[id];
    if (r.x < 0 || r.y < 0 || r.x + r.w > 1920 || r.y + r.h > 1080) ctrl.problemi.push(`fuori schermo: ${id}`);
    for (const j of ids) if (j > id) { const q = R[j]; if (r.x < q.x + q.w && q.x < r.x + r.w && r.y < q.y + q.h && q.y < r.y + r.h) ctrl.problemi.push(`sovrapposti: ${id} / ${j}`); }
  }
  // le frecce non devono attraversare altri riquadri
  const segs = await pg.evaluate(() => [...document.querySelectorAll('#fr path[marker-end]')].map(p => p.getAttribute('d')));
  d.box.filter(b => b.padre && R[b.id] && R[b.padre]).forEach((b, k) => {
    const pts = [...segs[k].matchAll(/[ML]([\d.]+),([\d.]+)/g)].map(m => [+m[1], +m[2]]);
    for (let i = 0; i + 1 < pts.length; i++) {
      const [ax, ay] = pts[i], [bx, by] = pts[i + 1];
      for (const id of ids) { if (id === b.id || id === b.padre) continue; const r = R[id];
        const x0 = Math.min(ax, bx), x1 = Math.max(ax, bx), y0 = Math.min(ay, by), y1 = Math.max(ay, by);
        if (x1 > r.x && x0 < r.x + r.w && y1 > r.y && y0 < r.y + r.h) ctrl.problemi.push(`freccia ${b.padre}->${b.id} attraversa ${id}`); }
    }
  });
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
    await pg.evaluate(SCRIVI_FRECCE, d.box.filter(b => (b.ordine ?? 0) <= k));
    await pg.screenshot({ path: path.join(out, `passo_${String(k).padStart(2, '0')}.png`) });
  }
  fs.writeFileSync(path.join(out, 'controllo.json'), JSON.stringify(ctrl, null, 1));
  console.log(ctrl.problemi.length ? 'PROBLEMI: ' + ctrl.problemi.join('; ') : 'OK senza problemi', '| passi:', ord.length, '| carattere min', ctrl.carattere_min_px);
  await br.close();
})();
