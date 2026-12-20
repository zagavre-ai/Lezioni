import sys,os,json,shutil,subprocess,base64
from playwright.sync_api import sync_playwright
CH='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
F='/home/user/Lezioni/kit/caratteri/'
LOGO=base64.b64encode(open('/home/user/Lezioni/kit/docenti/Telesio_logo_blu.svg','rb').read()).decode()
HTML="""<!doctype html><meta charset=utf-8><style>
@font-face{font-family:BG;font-weight:800;src:url('file://@F@BricolageGrotesque-ExtraBold.ttf')}
@font-face{font-family:FG;font-weight:500;src:url('file://@F@Figtree-Medium.ttf')}@font-face{font-family:FG;font-weight:700;src:url('file://@F@Figtree-Bold.ttf')}@font-face{font-family:FG;font-weight:800;src:url('file://@F@Figtree-ExtraBold.ttf')}
*{box-sizing:border-box;margin:0;padding:0}body{width:1920px;height:1080px;background:#fff;font-family:FG;color:#0B1530;position:relative;overflow:hidden}
.logo{position:absolute;left:60px;top:30px;height:50px}.kick{position:absolute;left:60px;top:100px;font-weight:800;font-size:24px;letter-spacing:.16em;color:#2060AF;text-transform:uppercase}
.tit{position:absolute;left:60px;top:140px;font-family:BG;font-weight:800;font-size:62px;color:#0B1530}
.cap{position:absolute;left:60px;right:60px;bottom:40px;min-height:120px;padding:22px 36px;border-radius:22px;background:#F4F7FC;border:2px solid #dfe5ef;font-weight:600;font-size:38px;line-height:1.28;box-shadow:0 10px 30px rgba(60,70,90,.10);display:flex;align-items:center}
.el{position:absolute;opacity:0}
.card{position:absolute;border-radius:24px;background:#fff;border:3px solid #dfe5ef;box-shadow:0 14px 34px rgba(60,70,90,.14);padding:20px 24px;text-align:center;font-weight:700;font-size:36px;line-height:1.2}
.pill{position:absolute;border-radius:16px;padding:12px 22px;font-weight:800;font-size:36px;text-align:center;border:4px solid}
.t{position:absolute;font-weight:700;font-size:38px;text-align:center;line-height:1.2}
</style><body><img class=logo src="data:image/svg+xml;base64,@L@"><div class=kick id=kick></div><div class=tit id=tit></div><div id=stage></div><div class=cap id=cap></div>
<script>
const E=x=>{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)};const EB=x=>{x=Math.max(0,Math.min(1,x));const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
let SP,els={};
const $=(h)=>{const d=document.createElement('div');d.innerHTML=h;return d.firstElementChild};
function add(id,h){const e=$(h);e.id=id;e.classList.add('el');document.getElementById('stage').appendChild(e);els[id]=e;return e}
// reveal: elemento id compare al tempo a (secondi) con durata d, scivola di dy
function R(id,a,t,dy=40,d=.6,sc=0){const e=els[id];const v=EB((t-a)/d);e.style.opacity=Math.min(1,v>0?E((t-a)/.35):0);e.style.transform=`translateY(${(1-v)*dy}px) scale(${sc?(1-sc)+sc*Math.min(1,v):1})`}
function F(id,a,b,t){const e=els[id];e.style.opacity=1-E((t-a)/(b-a))}
window.init=function(sp){SP=sp;document.getElementById('kick').textContent=sp.kick;document.getElementById('tit').textContent=sp.title;SC[sp.scene].init(sp)}
window.draw=function(t){const sp=SP;let cur='';for(const s of sp.segs){if(t>=s[0])cur=s[2]}
 const c=document.getElementById('cap');if(c.dataset.k!=cur){c.dataset.k=cur;c.textContent=cur}
 SC[sp.scene].draw(t,sp.segs.map(s=>s[0]))}
const SC={};
@SCENES@
</script>"""
def render(spec,out,fps=24):
    pass
    html=HTML.replace('@F@',F).replace('@L@',LOGO).replace('@SCENES@',open('/home/user/lav/tools/scenes.js').read())
    tmp=out+'_f';shutil.rmtree(tmp,ignore_errors=True);os.makedirs(tmp);open(tmp+'/p.html','w').write(html)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=CH,args=['--allow-file-access-from-files','--no-sandbox']);pg=b.new_page(viewport={'width':1920,'height':1080})
        pg.goto('file://'+tmp+'/p.html');pg.evaluate('document.fonts.ready');pg.evaluate('(s)=>init(s)',spec)
        N=int(round(spec['dur']*fps))
        for n in range(N):
            pg.evaluate('(t)=>draw(t)',n/fps);pg.screenshot(path='%s/%05d.jpg'%(tmp,n+1),type='jpeg',quality=92)
        b.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(fps),'-i',tmp+'/%05d.jpg','-vf','fps=30,format=yuv420p','-frames:v',str(int(round(spec['dur']*30))),'-c:v','libx264','-preset','veryfast','-crf','16',out],check=True)
    shutil.rmtree(tmp)
