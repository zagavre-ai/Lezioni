# schede blu animate del modello Spagnolo (schede_spagnolo.py), con chromium locale
import os,sys,shutil,subprocess,json,hashlib
sys.path.insert(0,'/home/user/Lezioni/scambio/strumenti')
import schede_spagnolo as d
from playwright.sync_api import sync_playwright
def render(spec,outdir,fps=15):
    h=hashlib.md5(json.dumps([spec,fps],sort_keys=True).encode()).hexdigest()
    if os.path.exists(outdir+'/.ok') and open(outdir+'/.ok').read()==h:return int(round(spec['dur']*fps))
    shutil.rmtree(outdir,ignore_errors=True);os.makedirs(outdir)
    html='<!doctype html><meta charset=utf-8><style>%s</style><body>%s'%(d.CSS,d.BODY);open(outdir+'/p.html','w').write(html)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--allow-file-access-from-files']);pg=b.new_page(viewport={'width':1920,'height':1080})
        pg.goto('file://'+outdir+'/p.html');pg.evaluate('document.fonts.ready');pg.add_script_tag(content=d.JS);pg.evaluate('(s)=>init(s)',spec)
        N=int(round(spec['dur']*fps))
        for n in range(N):
            pg.evaluate('([t,f])=>draw(t,f)',[n/fps,n]);pg.screenshot(path='%s/%05d.jpg'%(outdir,n+1),type='jpeg',quality=93)
        b.close()
    open(outdir+'/.ok','w').write(h);return N
