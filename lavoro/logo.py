import asyncio,sys
from playwright.sync_api import sync_playwright
svg=open('/home/user/Lezioni/kit/docenti/Telesio_logo_blu.svg').read()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=b.new_page(viewport={'width':900,'height':400},device_scale_factor=1)
    pg.set_content('<body style="margin:0;background:transparent"><div id=l style="width:900px;display:inline-block">'+svg+'</div></body>')
    el=pg.query_selector('svg'); print(el.bounding_box())
    pg.screenshot(path='logo.png',omit_background=True,clip=el.bounding_box())
    b.close()
