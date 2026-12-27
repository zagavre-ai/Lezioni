const {chromium}=require('playwright');const fs=require('fs');
const [svg,png,scale]=[process.argv[2],process.argv[3],parseFloat(process.argv[4]||'1')];
const font='/tmp/claude-0/s/450045543320/scratchpad/t/node_modules/@fontsource/figtree/files/figtree-latin-400-normal.woff2';
const src=fs.readFileSync(svg,'utf8');const m=src.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/);
const W=Math.ceil(+m[1]),H=Math.ceil(+m[2]);
const html=`<style>@font-face{font-family:Figtree;src:url(file://${font})}body{margin:0}</style>`+src;
fs.writeFileSync('/tmp/claude-0/s/450045543320/scratchpad/t/_r_'+require('path').basename(svg)+'.html',html);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:W,height:H},deviceScaleFactor:scale});
await p.goto('file:///tmp/claude-0/s/450045543320/scratchpad/t/_r_'+require('path').basename(svg)+'.html');await p.waitForTimeout(400);await p.screenshot({path:png});await b.close();})();
