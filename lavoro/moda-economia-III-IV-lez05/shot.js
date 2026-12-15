// uso: node shot.js lista.json   lista = [{html:"/path.html", png:"/path.png", transp:false, js:"codice opzionale"}]
const { chromium } = require('playwright');
(async () => {
  const L = JSON.parse(require('fs').readFileSync(process.argv[2]));
  const br = await chromium.launch(); const pg = await br.newPage({ viewport: { width: 1920, height: 1080 } });
  let cur = null;
  for (const j of L) {
    if (cur !== j.html) { await pg.goto('file://' + j.html); await pg.waitForTimeout(150); await pg.evaluate(() => document.fonts.ready); cur = j.html; }
    if (j.js) await pg.evaluate(j.js);
    await pg.screenshot({ path: j.png, omitBackground: !!j.transp });
  }
  await br.close();
})();
