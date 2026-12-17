import time
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium', args=['--no-sandbox']); pg=b.new_page(viewport={'width':1920,'height':1080})
    pg.set_content('<body style="margin:0"><div id=a style="font:700 80px Figtree">Prova àèì</div></body>')
    t=time.time()
    for i in range(20): pg.screenshot(type='png')
    print((time.time()-t)/20)
    b.close()
