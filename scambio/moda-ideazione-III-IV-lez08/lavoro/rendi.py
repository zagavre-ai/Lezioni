import json,subprocess,sys,os
from playwright.sync_api import sync_playwright
FPS=30
def browser(p):
    return p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox','--allow-file-access-from-files'])
def rendi(html,params,tot,out,events=None,win=(0.25,0.85),quality=93,still=None,codec_args=None):
    """render(t) a 30 fps. events=None: ogni fotogramma; altrimenti solo nelle finestre intorno agli eventi (gli altri ripetono il precedente).
    still=t: salva un png di quel istante e basta."""
    n=int(round(tot*FPS))
    need=None
    if events is not None:
        need=set()
        for e in events:
            for i in range(max(0,int((e-win[0])*FPS)),min(n,int((e+win[1])*FPS)+1)): need.add(i)
        need.add(0)
    with sync_playwright() as p:
        br=browser(p); pg=br.new_page(viewport={'width':1920,'height':1080}); pg.goto('file://'+html); pg.wait_for_timeout(300)
        info=pg.evaluate('p=>setup(p)',params)
        if still is not None:
            pg.evaluate(f'render({still})'); pg.screenshot(path=out); br.close(); return info
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','ultrafast','-crf','12','-pix_fmt','yuv420p','-r',str(FPS),out],stdin=subprocess.PIPE)
        last=None
        for i in range(n):
            if need is None or i in need or last is None:
                pg.evaluate(f'render({i/FPS})'); last=pg.screenshot(type='jpeg',quality=quality)
            ff.stdin.write(last)
        ff.stdin.close(); ff.wait(); br.close()
    return info
