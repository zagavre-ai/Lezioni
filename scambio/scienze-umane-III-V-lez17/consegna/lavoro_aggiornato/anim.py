import sys,os,json,shutil,subprocess,html as H
sys.path.insert(0,'/home/user/w/b')
from gen_slides import LOGO
from playwright.sync_api import sync_playwright
BASE="""
*{box-sizing:border-box;margin:0}
body{width:1920px;height:1080px;background:#fff;font-family:Figtree;color:#0B1530;position:relative;overflow:hidden}
.bgc{position:absolute;border-radius:50%;background:#2060AF;opacity:.05}
.logo{position:absolute;left:80px;top:44px;height:64px}.logo svg{height:64px;width:auto}
.hr{position:absolute;left:80px;right:80px;top:124px;border-top:1.5px solid #e3e8f1}
.k{position:absolute;left:80px;top:146px;font-weight:700;font-size:26px;letter-spacing:.16em;color:#2060AF;text-transform:uppercase}
.tt{position:absolute;left:80px;top:186px;width:1760px;font-family:'Bricolage Grotesque';font-weight:800;font-size:60px;line-height:66px;color:#2060AF}
.foot{position:absolute;left:80px;right:80px;bottom:34px;border-top:1.5px solid #e3e8f1;padding-top:16px;display:flex;justify-content:space-between;font-weight:700;font-size:24px;letter-spacing:.14em;color:#2060AF}
.an{opacity:0}
.card{border:3px solid #dfe5f0;border-radius:22px;background:#fff;box-shadow:0 10px 30px rgba(60,70,90,.10);position:absolute}
.card.on{border-color:#FFE600;box-shadow:0 0 0 6px #FFE600,0 14px 34px rgba(60,70,90,.18)}
"""
JS="""
const ez=x=>1-Math.pow(1-x,3);
function draw(t){
 document.querySelectorAll('.bgc').forEach((e,i)=>{e.style.transform=`translate(${Math.sin(t/3+i)*40}px,${Math.cos(t/4+i*2)*30}px)`});
 document.querySelectorAll('.an').forEach(e=>{const t0=+e.dataset.t,d=+(e.dataset.d||.5);const p=Math.max(0,Math.min(1,(t-t0)/d));const q=ez(p);
   e.style.opacity=q;const k=e.dataset.m||'up';
   e.style.transform=k=='up'?`translateY(${(1-q)*36}px)`:(k=='left'?`translateX(${(1-q)*-60}px)`:(k=='pop'?`scale(${.85+.15*q})`:'none'));
   if(e.dataset.k=='path'){e.style.strokeDashoffset=(1-q)*(+e.dataset.len);e.style.opacity=p>0?1:0}
   const a=e.dataset.on0,b=e.dataset.on1; if(a!==undefined){e.classList.toggle('on',t>=+a&&t<+b)}
   const f=e.dataset.f1; if(f!==undefined){ if(t>+f){e.style.opacity=Math.max(.5,1-(t-+f)/.6*.5)} }
 });
}
"""
def render(page_html,dur,out,fps=15):
    tmp=out+'_f';shutil.rmtree(tmp,ignore_errors=True);os.makedirs(tmp)
    doc='<!doctype html><meta charset=utf-8><style>%s</style><body>%s'%(BASE,page_html)
    open(tmp+'/p.html','w').write(doc)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=["--allow-file-access-from-files"]);pg=b.new_page(viewport={'width':1920,'height':1080})
        pg.goto('file://'+tmp+'/p.html');pg.evaluate("document.fonts.ready");pg.add_script_tag(content=JS)
        N=int(round(dur*fps))
        for n in range(N):
            pg.evaluate("t=>draw(t)",n/fps);pg.screenshot(path='%s/%05d.jpg'%(tmp,n+1),type='jpeg',quality=92)
        b.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(fps),'-i',tmp+'/%05d.jpg','-vf','fps=30,format=yuv420p','-frames:v',str(int(round(dur*30))),'-c:v','libx264','-preset','veryfast','-crf','16',out],check=True)
    shutil.rmtree(tmp)
def frame(kick,title,pg):
    return f"""<div class=bgc style="width:700px;height:700px;left:1300px;top:300px"></div><div class=bgc style="width:420px;height:420px;left:-100px;top:700px"></div>
<div class=logo>{LOGO}</div><div class=hr></div><div class=k>{kick}</div><div class=tt>{title}</div>
<div class=foot><span>SCIENZE UMANE</span><span>Pagina {pg}</span></div>"""
def approf(title,steps,times,dur,out,pg,kick='Approfondimento animato'):
    import math
    body=frame(kick,title,pg)
    hs=[64+(44 if b else 0)+40*(max(1,math.ceil(len(b)/92)) if b else 0)-(40 if not b else 0) for a,b in steps]
    hs=[max(h,100) for h in hs]
    gap=14;tot=sum(hs)+gap*(len(hs)-1);top=290+max(0,(930-290-tot)//2)
    y=top
    for i,((a,b),t) in enumerate(zip(steps,times)):
        end=times[i+1] if i+1<len(times) else dur;h=hs[i]
        body+=f"""<div class="card an" data-t="{t}" data-m="left" data-on0="{t}" data-on1="{end}" style="left:80px;top:{y}px;width:1760px;height:{h}px;padding:8px 34px 0 150px">
<div style="position:absolute;left:34px;top:{h//2-38}px;width:76px;height:76px;border-radius:50%;background:#FFE600;border:3px solid #0B1530;font-family:'Bricolage Grotesque';font-weight:800;font-size:44px;line-height:70px;text-align:center">{i+1}</div>
<div style="font-family:'Bricolage Grotesque';font-weight:800;font-size:44px;line-height:48px;color:#2060AF;{'margin-top:'+str((h-56)//2-8)+'px' if not b else ''}">{a}</div>
<div style="font-size:35px;line-height:40px">{b}</div></div>"""
        y+=h+gap
    render(body,dur,out)
def glossario(terms,times,dur,out,pg):
    body=frame("Glossario animato","Le parole della lezione",pg)
    cw=860;ch=134
    for i,((a,b),t) in enumerate(zip(terms,times)):
        end=times[i+1] if i+1<len(times) else dur
        col=i//5;row=i%5
        body+=f"""<div class="card an" data-t="{t}" data-m="pop" data-on0="{t}" data-on1="{end}" style="left:{80+col*(cw+40)}px;top:{290+row*(ch+8)}px;width:{cw}px;height:{ch}px;padding:12px 28px">
<div style="font-family:'Bricolage Grotesque';font-weight:800;font-size:38px;line-height:42px;color:#2060AF">{a}</div><div style="font-size:31px;line-height:36px">{b}</div></div>"""
    render(body,dur,out)
def compiti(items,times,dur,out,pg):
    body=frame("Compiti","Svolgi i compiti qui sotto",pg)
    for i,(t,tm) in enumerate(zip(items,times)):
        end=times[i+1] if i+1<len(times) else dur
        body+=f"""<div class="card an on" data-t="{tm}" data-d=".4" data-m="up" data-f1="{end-.3}" style="left:80px;top:300px;width:1760px;padding:26px 40px;font-size:38px;line-height:50px">{'<div style="font-family:Bricolage Grotesque;font-weight:800;font-size:44px;color:#2060AF;margin-bottom:8px">Compito %d</div>'%(i+1) if i<4 else ''}{t}</div>"""
    render(body,dur,out)
