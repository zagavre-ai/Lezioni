import time
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=b.new_page(viewport={'width':1920,'height':1080})
    pg.set_content('<body style="background:#fff"><div id=a style="font:80px sans-serif">x</div></body>')
    t=time.time()
    for i in range(60):
        pg.evaluate(f"document.getElementById('a').style.marginLeft='{i*10}px'"); pg.screenshot(type='jpeg',quality=92)
    print('jpeg fps',60/(time.time()-t))
    t=time.time()
    for i in range(30):
        pg.screenshot(type='png')
    print('png fps',30/(time.time()-t))
