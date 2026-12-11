import sys,json
from playwright.sync_api import sync_playwright
html,data,t,out=sys.argv[1],json.loads(sys.argv[2]) if sys.argv[2].startswith('{') else json.load(open(sys.argv[2])),float(sys.argv[3]),sys.argv[4]
if 'k' in data and False: pass
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');pg=b.new_page(viewport={'width':1920,'height':1080})
    pg.goto('file://'+html);pg.wait_for_timeout(400)
    pg.evaluate("d=>init(d)",data);pg.evaluate(f"render({t})");pg.screenshot(path=out);b.close()
