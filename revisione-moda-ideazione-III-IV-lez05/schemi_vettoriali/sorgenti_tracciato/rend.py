import sys
from playwright.sync_api import sync_playwright
svg,out,sc=sys.argv[1],sys.argv[2],float(sys.argv[3]) if len(sys.argv)>3 else 1
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':3196,'height':1312},device_scale_factor=sc)
    pg.goto('file://'+svg);pg.screenshot(path=out);b.close()
