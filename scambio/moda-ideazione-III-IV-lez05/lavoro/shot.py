import sys;sys.path.insert(0,'/home/user/w/pr2')
from scenes import *
what=sys.argv[1];t=float(sys.argv[2])
if what.startswith('m'):
    n=int(what[1]);h=sc_mappa(n)[0]
elif what.startswith('a'):h=sc_approf(int(what[1]))[0]
elif what=='cover':h=sc_cover()
elif what.startswith('t'):h=sc_titolo(int(what[1]))
open(OUT+'s_'+what+'.html','w').write(h)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']);pg=br.new_page(viewport={'width':1920,'height':1080})
    pg.goto('file://'+OUT+'s_'+what+'.html');pg.wait_for_timeout(500);pg.evaluate(f'render({t})');pg.screenshot(path=f'/home/user/w/sc/s_{what}.png')
