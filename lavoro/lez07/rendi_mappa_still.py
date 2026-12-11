import sys,json
from playwright.sync_api import sync_playwright
M=json.load(open('mappe.json'))
with sync_playwright() as p:
    from pw import lancia;b=lancia(p);pg=b.new_page(viewport={'width':1920,'height':1080})
    for m in M:
        pg.goto('file:///home/user/Lezioni/lavoro/lez07/mappa.html');pg.wait_for_timeout(300)
        r=pg.evaluate('setMap(%s)'%json.dumps(m,ensure_ascii=False))
        pg.evaluate('render(999,%s)'%json.dumps([[0,1]]*len(m['nodi'])))
        pg.screenshot(path='/work/mappa%d.png'%m['id'])
        print(m['id'],[(a[0],round(a[4])) for a in r if a[4]>1040])
    b.close()
