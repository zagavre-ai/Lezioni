// uso: node render.js file.svg out.png scala
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [svg, out, sc] = process.argv.slice(2);
  const s = fs.readFileSync(svg, 'utf8');
  const m = s.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/);
  const W = Math.round(+m[1]), H = Math.round(+m[2]), k = +sc || 4;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: k });
  await p.setContent(`<html><body style="margin:0;background:#fff"><div style="width:${W}px;height:${H}px">${s}</div></body></html>`);
  await p.waitForTimeout(300);
  await p.screenshot({ path: out, clip: { x: 0, y: 0, width: W, height: H } });
  await b.close();
})();
