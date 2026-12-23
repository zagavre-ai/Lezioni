import json, subprocess, os, sys
from multiprocessing import Pool
CHROME='/opt/pw-browsers/chromium'
FPS=30
def anim_frames(events,dur,pre=1.0,post=1.2):
    """insieme dei fotogrammi da rendere davvero (finestre intorno agli eventi); gli altri ripetono l'ultimo"""
    n=int(round(dur*FPS)); need=set([0,n-1])
    for e in events:
        a=max(0,int((e-pre)*FPS)); b=min(n,int((e+post)*FPS)+1)
        need.update(range(a,b))
    return n,need
def _job(a):
    html,dur,events,out,opts=a
    from playwright.sync_api import sync_playwright
    n,need=anim_frames(events,dur,opts.get('pre',1.0),opts.get('post',1.2))
    if opts.get('all'): need=set(range(n))
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path=CHROME,args=['--no-sandbox'])
        pg=br.new_page(viewport={'width':1920,'height':1080})
        pg.goto('file://'+html); pg.wait_for_timeout(500)
        pg.evaluate("document.fonts.ready")
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-r',str(FPS),out],stdin=subprocess.PIPE)
        last=None
        for i in range(n):
            if i in need or last is None:
                pg.evaluate(f"render({i/FPS})"); last=pg.screenshot(type='jpeg',quality=94)
            ff.stdin.write(last)
        ff.stdin.close(); ff.wait(); br.close()
    return out
def _still(a):
    html,t,out=a
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path=CHROME,args=['--no-sandbox'])
        pg=br.new_page(viewport={'width':1920,'height':1080})
        pg.goto('file://'+html); pg.wait_for_timeout(500)
        pg.evaluate(f"render({t})"); pg.screenshot(path=out,type='png'); br.close()
    return out
def render_many(jobs,procs=4):
    """jobs: lista di (html,dur,events,out,opts)"""
    with Pool(procs) as P: return P.map(_job,jobs,chunksize=1)
def stills(jobs,procs=4):
    with Pool(procs) as P: return P.map(_still,jobs,chunksize=1)
