import sys,os,json,shutil,subprocess
from playwright.sync_api import sync_playwright
CSS="""*{box-sizing:border-box;margin:0;padding:0}body{width:1920px;height:1080px;background:#fff;font-family:'Figtree';color:#0B1530;position:relative;overflow:hidden}
.abs{position:absolute}.k{font-weight:700;letter-spacing:.2em;font-size:28px;color:#2060AF;text-transform:uppercase}
.t{font-family:'Bricolage Grotesque';font-weight:800;color:#2060AF;line-height:1.05}
.tile{position:absolute;border:5px solid #D5DEEE;border-radius:26px;background:#fff;box-shadow:0 10px 26px rgba(40,55,90,.13);padding:22px 30px;opacity:0}
.tile h3{font-family:'Bricolage Grotesque';font-weight:800;font-size:44px;color:#2060AF;margin-bottom:10px;line-height:1.05}
.tile p{font-weight:500;font-size:34px;line-height:1.25}
.tile.on{border-color:#FFE600;box-shadow:0 0 0 5px rgba(255,230,0,.6),0 12px 30px rgba(40,55,90,.2)}
.num{position:absolute;left:-22px;top:-22px;width:56px;height:56px;border-radius:50%;background:#FFE600;border:3px solid #0B1530;font-weight:800;font-size:30px;display:flex;align-items:center;justify-content:center}
#ft{position:absolute;left:96px;top:1022px;font-weight:700;font-size:26px;color:#5A6B8A}
.blob{position:absolute;border-radius:50%;filter:blur(70px);opacity:.35}
"""
JS="""const E=x=>{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)};const EB=x=>{x=Math.max(0,Math.min(1,x));const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
window.draw=function(t){
 document.querySelectorAll('[data-in]').forEach(e=>{const a=+e.dataset.in;const v=EB((t-a)/.55);e.style.opacity=Math.min(1,v>0?1:0)*(t>=a?1:0);e.style.transform=`translateY(${(1-v)*60}px) scale(${.9+.1*Math.min(1,v)})`;
   const on=e.dataset.a!==undefined&&t>=+e.dataset.a&&t<+e.dataset.b;e.classList.toggle('on',on);if(e.dataset.out&&t>=+e.dataset.out)e.style.opacity=0;});
 document.querySelectorAll('[data-fade]').forEach(e=>{const a=+e.dataset.fade;e.style.opacity=E((t-a)/.5)});
 document.querySelectorAll('[data-line]').forEach(e=>{const a=+e.dataset.line,l=+e.dataset.len;e.style.strokeDashoffset=l*(1-E((t-a)/.6));e.style.opacity=t>=a?1:0});
 document.querySelectorAll('.blob').forEach((e,i)=>{e.style.transform=`translate(${Math.sin(t*.4+i)*90}px,${Math.cos(t*.35+i*2)*60}px)`});
 const fo=document.getElementById('fo');if(fo){const D=+fo.dataset.d;fo.style.opacity=1-Math.max(0,Math.min(1,(t-(D-.4))/.4))}
};"""
BG='<div class=blob style="left:1300px;top:-200px;width:700px;height:700px;background:#9CC3F2"></div><div class=blob style="left:-250px;top:700px;width:700px;height:600px;background:#FFF1A6"></div>'
def render(html,dur,out,fps=15,post=None):
    tmp=out+'_f';shutil.rmtree(tmp,ignore_errors=True);os.makedirs(tmp)
    page=f"<!doctype html><meta charset=utf-8><style>{CSS}</style><body>{BG}<div id=fo data-d={dur} class=abs style='inset:0'>{html}</div><div id=ft>Scienze umane</div>"
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');pg=b.new_page(viewport={'width':1920,'height':1080})
        pg.set_content(page);pg.evaluate("document.fonts.ready");pg.add_script_tag(content=JS)
        if post: print(pg.evaluate(post))
        N=int(round(dur*fps))
        for n in range(N):
            pg.evaluate("t=>draw(t)",n/fps);pg.screenshot(path='%s/%05d.jpg'%(tmp,n+1),type='jpeg',quality=92)
        b.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(fps),'-i',tmp+'/%05d.jpg','-vf','fps=30,format=yuv420p','-frames:v',str(int(round(dur*30))),'-c:v','libx264','-preset','veryfast','-crf','16',out],check=True)
    shutil.rmtree(tmp)
def head(kick,title,t0=0.2):
    return f'<div class="abs k" data-fade={t0} style="left:96px;top:60px">{kick}</div><div class="abs t" data-fade={t0+.2} style="left:96px;top:110px;width:1700px;font-size:76px">{title}</div>'
def tile(x,y,w,h,hd,tx,ti,a,b,num=None):
    n=f'<div class=num>{num}</div>' if num else ''
    return f'<div class=tile data-in={ti:.2f} data-a={a:.2f} data-b={b:.2f} style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{n}<h3>{hd}</h3><p>{tx}</p></div>'
def arrow(x1,y1,x2,y2,ti):
    import math
    L=math.hypot(x2-x1,y2-y1)
    return f'<svg class=abs style="left:0;top:0" width=1920 height=1080><defs><marker id=m viewBox="0 0 10 10" refX=8 refY=5 markerWidth=7 markerHeight=7 orient=auto><path d="M0 0L10 5L0 10z" fill="#0B1530"/></marker></defs><line data-line={ti:.2f} data-len={L:.0f} x1={x1} y1={y1} x2={x2} y2={y2} stroke="#0B1530" stroke-width=5 stroke-dasharray={L:.0f} stroke-dashoffset={L:.0f} marker-end="url(#m)"/></svg>'
