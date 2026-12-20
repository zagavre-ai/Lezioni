import sys,os,shutil,subprocess,json
sys.path.insert(0,'/home/user/w/b')
import schede_spagnolo as d
from playwright.sync_api import sync_playwright
def render_many(items):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=["--allow-file-access-from-files"]);pg=b.new_page(viewport={'width':1920,'height':1080},device_scale_factor=1)
        for spec,out,fps in items:
            tmp=out+'_f';shutil.rmtree(tmp,ignore_errors=True);os.makedirs(tmp)
            html='<!doctype html><meta charset=utf-8><style>%s</style><body>%s'%(d.CSS,d.BODY);open(tmp+'/p.html','w').write(html)
            pg.goto('file://'+os.path.abspath(tmp+'/p.html'));pg.evaluate("document.fonts.ready");pg.add_script_tag(content=d.JS);pg.evaluate("(s)=>init(s)",spec)
            N=int(round(spec['dur']*fps))
            for n in range(N):
                pg.evaluate("([t,f])=>draw(t,f)",[n/fps,n]);pg.screenshot(path='%s/%05d.jpg'%(tmp,n+1),type='jpeg',quality=93)
            nf=int(round(spec['dur']*30))
            subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(fps),'-i',tmp+'/%05d.jpg','-vf','fps=30,format=yuv420p','-frames:v',str(nf),'-c:v','libx264','-preset','veryfast','-crf','16',out],check=True)
            shutil.rmtree(tmp);print('reso',out,flush=True)
        b.close()
