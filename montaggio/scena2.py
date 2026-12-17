import json,os,subprocess,sys
from lib import *
from playwright.sync_api import sync_playwright
def render_html(html,out_mp4,dur,fps=30,anim=None,tmp=None,crf=16):
    """html: stringa con render(t). anim: lista [t0,t1] finestre animate (altrove si tiene il fotogramma). Video muto."""
    os.makedirs(os.path.dirname(out_mp4),exist_ok=True)
    hp=out_mp4+'.html';open(hp,'w').write(html)
    nF=int(round(dur*fps))
    def animated(t):
        if anim is None:return True
        return any(a<=t<=b for a,b in anim)
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate',str(fps),'-i','-','-vf','format=yuv420p','-c:v','libx264','-preset','veryfast','-crf',str(crf),'-r',str(fps),out_mp4],stdin=subprocess.PIPE)
    with sync_playwright() as p:
        br=browser(p);pg=br.new_page(viewport={'width':1920,'height':1080})
        pg.goto('file://'+hp);pg.wait_for_timeout(350)
        last=None
        for i in range(nF):
            t=i/fps
            if last is None or animated(t):
                pg.evaluate(f'render({t:.4f})');last=pg.screenshot(type='png')
            ff.stdin.write(last)
        ff.stdin.close();ff.wait();br.close()
    return nF
BLUE=FONTCSS+'''
html,body{background:#0B1530}
#bg{position:absolute;inset:0;background:radial-gradient(1200px 800px at var(--x1,20%) var(--y1,30%),#1d3f94 0%,rgba(29,63,148,0) 60%),radial-gradient(1000px 700px at var(--x2,80%) var(--y2,80%),#14337f 0%,rgba(20,51,127,0) 60%),#0B1530}
.kk{position:absolute;left:0;right:0;text-align:center;font:700 28px FigB;letter-spacing:.2em;color:#9DB9F2}
.big{position:absolute;left:120px;right:120px;text-align:center;font:800 92px/1.08 Bri;color:#fff}
.yel{color:#FFE600}
'''
BLUEJS='''
const ease=x=>{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)};
function bgmove(t){const b=document.getElementById('bg');b.style.setProperty('--x1',(20+12*Math.sin(t*.5))+'%');b.style.setProperty('--y1',(30+10*Math.cos(t*.4))+'%');b.style.setProperty('--x2',(80-12*Math.sin(t*.45))+'%');b.style.setProperty('--y2',(80-8*Math.cos(t*.35))+'%')}
'''
