import sys,json,copy,os
sys.path.insert(0,os.path.dirname(__file__))
import mappe,mappe_def
from mappe import *
from playwright.sync_api import sync_playwright
out=W+'mappe/';res={}
def esc_spec(sp):
    return sp
for n,sp in mappe_def.M.items():
    m=Map(sp);m.build()
    # escape testo
    for b in m.boxes: b['lines']=[(i,mappe.esc(l),bu) for i,l,bu in b['lines']]
    svg=m.svg(reveal=False);open(out+f'mappa{n}.svg','w').write(svg)
    res[n]=dict(maxy=m.maxy,boxes=[(b['id'],b['x'],b['y'],b['w'],b['h']) for b in m.boxes],order=m.order)
    print(n,'maxy',m.maxy,'bus',m.bus)
json.dump(res,open(out+'layout.json','w'))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']);pg=b.new_page(viewport={'width':1920,'height':1080})
    for n in mappe_def.M:
        open(out+f'v{n}.html','w').write('<body style="margin:0">'+open(out+f'mappa{n}.svg').read())
        pg.goto('file://'+out+f'v{n}.html');pg.wait_for_timeout(500);pg.screenshot(path=out+f'mappa{n}.png')
