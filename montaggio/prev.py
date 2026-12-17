import sys
from playwright.sync_api import sync_playwright
from lib import *
import scenes
def snap(sc,ts,tag):
    hp=W+f'/prev_{tag}.html';open(hp,'w').write(sc['html'])
    with sync_playwright() as p:
        br=browser(p);pg=br.new_page(viewport={'width':1920,'height':1080});pg.goto('file://'+hp);pg.wait_for_timeout(300)
        for t in ts:
            pg.evaluate(f'render({t})');pg.screenshot(path=W+f'/prev_{tag}_{t}.png')
        br.close()
if __name__=='__main__':
    exec(sys.argv[1])
