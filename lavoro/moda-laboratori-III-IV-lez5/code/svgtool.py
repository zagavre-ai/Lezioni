#!/usr/bin/env python3
"""uso: svgtool.py N [zoom]   -> svg/figNN.svg renderizzato e confrontato con l'originale fig NN (indice 0-22).
Scrive svg/cmpNN.png (originale | svg | sovrapposizione) e svg/rNN.png (solo svg a larghezza originale*zoom)."""
import sys,json
from PIL import Image,ImageChops
from playwright.sync_api import sync_playwright
W='/tmp/claude-0/s/954032300264/scratchpad/lez5/'
n=int(sys.argv[1]);z=float(sys.argv[2]) if len(sys.argv)>2 else 1
F=[i for i in json.load(open(W+'b/items.json')) if i['k']=='img'][n]
w,h=F['wh'];sv=W+f'svg/fig{n:02d}.svg'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':int(w*z),'height':int(h*z)})
    open(W+f'svg/tmp_view{n:02d}.html','w').write(f'<body style="margin:0;background:#fff"><img src="fig{n:02d}.svg" style="width:{int(w*z)}px;height:{int(h*z)}px;display:block">')
    pg.goto('file://'+W+f'svg/tmp_view{n:02d}.html')
    pg.wait_for_timeout(600);pg.screenshot(path=W+f'svg/r{n:02d}.png');b.close()
a=Image.open(W+F['file']).convert('RGB').resize((int(w*z),int(h*z)),Image.LANCZOS)
r=Image.open(W+f'svg/r{n:02d}.png').convert('RGB')
ov=Image.blend(a,r,0.5)
d=ImageChops.difference(a.convert('L'),r.convert('L'))
S=Image.new('RGB',(a.width*3+20,a.height),'white');S.paste(a,(0,0));S.paste(r,(a.width+10,0));S.paste(ov,(2*a.width+20,0))
S.save(W+f'svg/cmp{n:02d}.png');print('ok',F['file'],a.size)
