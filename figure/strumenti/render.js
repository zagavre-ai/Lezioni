// uso: node render.js in.svg out.png scala
const { chromium } = require('playwright');
(async () => {
  const [,, svg, out, sc] = process.argv;
  const fs = require('fs');
  const s = fs.readFileSync(svg, 'utf8');
  const m = s.match(/viewBox="0 0 (\d+) (\d+)"/);
  const w = +m[1], h = +m[2], k = +(sc || 4);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: k });
  await p.setContent('<html><body style="margin:0;background:#fff">' + s + '</body></html>');
  await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: out, clip: { x: 0, y: 0, width: w, height: h } });
  await b.close();
})();
