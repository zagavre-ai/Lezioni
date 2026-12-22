import sys, numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
def render(svg,W,H,S,out):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=b.new_page(viewport={'width':W*S,'height':H*S})
        pg.set_content(f'<body style="margin:0"><img src="data:image/svg+xml;utf8,{__import__("urllib.parse").parse.quote(open(svg).read())}" style="width:{W*S}px;height:{H*S}px;display:block">')
        pg.wait_for_timeout(300); pg.screenshot(path=out); b.close()
if __name__=='__main__':
    png,svg=sys.argv[1:3]; S=4
    o=Image.open(png).convert('RGB'); W,H=o.size
    render(svg,W,H,S,'r.png')
    r=Image.open('r.png').convert('RGB'); ob=o.resize((W*S,H*S),Image.LANCZOS)
    d=np.abs(np.asarray(r).astype(int)-np.asarray(ob).astype(int)).max(2)
    print('diff medio',d.mean().round(2),'pixel>80:',round((d>80).mean()*100,2),'%')
    # affianca un dettaglio
    cx,cy=W*S//3,H*S//4
    box=(cx,cy,cx+600,cy+400)
    S2=Image.new('RGB',(1200,400));S2.paste(ob.crop(box),(0,0));S2.paste(r.crop(box),(600,0));S2.save('side.png')
