import sys,json,glob
from playwright.sync_api import sync_playwright
EXE=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome')[0]
def shot(html,data,t,out):
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path=EXE,args=['--no-sandbox','--allow-file-access-from-files']);pg=br.new_page(viewport={'width':1920,'height':1080})
        pg.goto('file:///tmp/claude-0/s/859877325679/scratchpad/w/scene/'+html);pg.wait_for_timeout(300)
        pg.evaluate('setData(%s)'%json.dumps(data));pg.wait_for_timeout(500)
        pg.evaluate(f'render({t})');pg.screenshot(path=out);br.close()
