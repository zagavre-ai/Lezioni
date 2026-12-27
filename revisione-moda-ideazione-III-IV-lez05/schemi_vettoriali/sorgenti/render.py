from playwright.sync_api import sync_playwright
svg=open('/home/user/w/vec/image15.svg').read()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox'])
    for w,h in [(1708,624),(3416,1248)]:
        pg=b.new_page(viewport={'width':w,'height':h})
        pg.set_content(f'<body style="margin:0"><div style="width:{w}px;height:{h}px">{svg.replace("width=\"3416\" height=\"1248\"",f"width=\"{w}\" height=\"{h}\"",1)}</div></body>')
        pg.wait_for_timeout(300)
        pg.screenshot(path='/home/user/w/vec/image15_render.png' if w==3416 else '/home/user/w/vec/work15/r_half.png')
    b.close()
