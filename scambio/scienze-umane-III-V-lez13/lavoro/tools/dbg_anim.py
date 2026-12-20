import sys;sys.path.insert(0,'/home/user/lav/tools')
import mk_anim,anim
from playwright.sync_api import sync_playwright
k=sys.argv[1];times=[float(x) for x in sys.argv[2:]]
sp=getattr(mk_anim,"spec_"+k)() if k in ("GL","CP") else mk_anim.spec(k)
html=anim.HTML.replace('@F@',anim.F).replace('@L@',anim.LOGO).replace('@SCENES@',open('/home/user/lav/tools/scenes.js').read())
open('/tmp/dbg.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=anim.CH,args=['--allow-file-access-from-files','--no-sandbox']);pg=b.new_page(viewport={'width':1920,'height':1080})
    pg.goto('file:///tmp/dbg.html');pg.evaluate('document.fonts.ready');pg.evaluate('(s)=>init(s)',sp)
    for t in times: pg.evaluate('(t)=>draw(t)',t);pg.screenshot(path=f'/home/user/lav/img/dbg_{k}_{int(t)}.png')
    b.close()
print(sp['dur'])
