import sys,os,json,shutil,subprocess
sys.path.insert(0,'/home/user/lav/tools')
import schede_spagnolo as d
from playwright.sync_api import sync_playwright
CH='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
d.JS=d.JS.replace("['Pausa del video · Quiz']","[sp.kick||'Pausa del video · Quiz']").replace("[...'Pausa del video · Quiz']","[...(sp.kick||'Pausa del video · Quiz')]").replace("Rispondi · premi <b class=cy>Check</b> · poi <b class=cy>Continua</b>","${sp.hint||'Rispondi · premi <b class=cy>Check</b> · poi <b class=cy>Continua</b>'}").replace('font-size:620px;-webkit-text-stroke-color:rgba(91,214,240,.22)">?</div>','font-size:620px;-webkit-text-stroke-color:rgba(91,214,240,.22)">${sp.ghost||"?"}</div>')
def render_many(items):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=CH,args=['--allow-file-access-from-files','--no-sandbox']);pg=b.new_page(viewport={'width':1920,'height':1080})
        for spec,out,fps in items:
            if os.path.exists(out): continue
            tmp=out+'_f';shutil.rmtree(tmp,ignore_errors=True);os.makedirs(tmp)
            open(tmp+'/p.html','w').write('<!doctype html><meta charset=utf-8><style>%s</style><body>%s'%(d.CSS,d.BODY))
            pg.goto('file://'+tmp+'/p.html');pg.evaluate("document.fonts.ready");pg.add_script_tag(content=d.JS);pg.evaluate("(s)=>init(s)",spec)
            N=int(round(spec['dur']*fps))
            for n in range(N):
                pg.evaluate("([t,f])=>draw(t,f)",[n/fps,n]);pg.screenshot(path='%s/%05d.jpg'%(tmp,n+1),type='jpeg',quality=93)
            nf=int(round(spec['dur']*30))
            subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(fps),'-i',tmp+'/%05d.jpg','-vf','fps=30,format=yuv420p','-frames:v',str(nf),'-c:v','libx264','-preset','veryfast','-crf','16',out],check=True)
            shutil.rmtree(tmp);print('reso',out,flush=True)
        b.close()
