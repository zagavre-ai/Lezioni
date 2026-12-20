import os, json, subprocess, html, math, wave
from playwright.sync_api import sync_playwright
W='/home/user/work'; K='/home/user/Lezioni/kit'
LOGO=open(K+'/docenti/Telesio_logo_blu.svg').read()
LOGOB=open('/home/user/work/b/logo_bianco.svg').read() if os.path.exists('/home/user/work/b/logo_bianco.svg') else LOGO
FONTS='''
@font-face{font-family:Fig;font-weight:400;src:url(file:///root/.fonts/Figtree-Regular.ttf)}
@font-face{font-family:Fig;font-weight:500;src:url(file:///root/.fonts/Figtree-Medium.ttf)}
@font-face{font-family:Fig;font-weight:600;src:url(file:///root/.fonts/Figtree-SemiBold.ttf)}
@font-face{font-family:Fig;font-weight:700;src:url(file:///root/.fonts/Figtree-Bold.ttf)}
@font-face{font-family:Fig;font-weight:800;src:url(file:///root/.fonts/Figtree-ExtraBold.ttf)}
@font-face{font-family:Bri;font-weight:800;src:url(file:///root/.fonts/BricolageGrotesque-ExtraBold.ttf)}
@font-face{font-family:Bri;font-weight:700;src:url(file:///root/.fonts/BricolageGrotesque-Bold.ttf)}
html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#fff;font-family:Fig;color:#0B1530}
*{box-sizing:border-box}
'''
class R:
    def __enter__(s):
        s.p=sync_playwright().start(); s.b=s.p.chromium.launch(executable_path='/opt/pw-browsers/chromium', args=['--no-sandbox']); s.pg=s.b.new_page(viewport={'width':1920,'height':1080}); return s
    def __exit__(s,*a): s.b.close(); s.p.stop()
    def shot(s,body,css,path,transparent=False):
        h=f'<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}{css}</style></head><body>{body}</body></html>'
        f=path+'.html'; open(f,'w').write(h)
        s.pg.goto('file://'+f); s.pg.wait_for_timeout(60)
        s.pg.screenshot(path=path,omit_background=transparent)
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def sh(c,**k):
    r=subprocess.run(c,capture_output=True,text=True,**k)
    if r.returncode: raise SystemExit('ERR '+' '.join(c)[:200]+'\n'+r.stderr[-800:])
    return r
