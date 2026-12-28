import sys, json, subprocess, numpy as np
sys.path.insert(0,'/tmp/claude-0/s/866124697466/work/c5p')
from PIL import Image
import io
from playwright.sync_api import sync_playwright
V='/tmp/claude-0/s/866124697466/work/c5v/v1.mp4'
ORIG='/tmp/claude-0/s/866124697466/work/c5p/clean.png'
W,H=1920,1080
K1,K2=325,3075           # frame IDR
OV=9
# scene: start frame, n frames, geometry
TL={n:(s,d) for n,s,d in json.load(open('/tmp/claude-0/s/866124697466/work/alb-cucina-III-IV-lez05/timeline_Parte1.json'))}
def fr(x): return int(round(x*30))
SC={}
# n frames of each scene = from timeline durations (dur seconds)
for n in ('SIG','COP','D0','ARGS','T1'):
    s,d=TL[n];SC[n]={'s':fr(s),'n':fr(d)}
for n in SC: print(n,SC[n])
GEO={'COP':dict(w=900,h=502,clip=(1100,560,1920,1030),anim=True),
     'D0':dict(w=900,h=502,clip=(1100,560,1920,1030),anim=False),
     'ARGS':dict(w=600,h=335,clip=(1270,560,1920,1030),anim=True)}
def ease(x):
    x=max(0,min(1,x));return 1-(1-x)**3
def alpha_scale(n,t):
    if not GEO[n]['anim']: return 1.0,1.02
    return ease((t-0.2)/0.8),1+0.02*t/10
class Chrome:
    def __init__(s):
        s.p=sync_playwright().start()
        s.br=s.p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args=['--no-sandbox'])
        s.pg=s.br.new_page(viewport={'width':W,'height':H})
        s.cur=None;s.cache={}
    def set(s,n):
        g=GEO[n]
        if s.cur==n: return
        open('/tmp/claude-0/s/866124697466/work/c5p/pg_%s.html'%n,'w').write(f'<html><body style="margin:0;width:1920px;height:1080px;background:#fff;overflow:hidden"><img id=i src="file://{ORIG}" style="position:absolute;right:60px;bottom:70px;width:{g["w"]}px;height:{g["h"]}px;object-fit:contain"></body></html>')
        s.pg.goto('file:///tmp/claude-0/s/866124697466/work/c5p/pg_%s.html'%n);s.pg.wait_for_function('document.getElementById("i").complete')
        s.cur=n
    def R(s,n,scale):
        key=(n,round(scale,4))
        if key in s.cache: return s.cache[key]
        s.set(n);x0,y0,x1,y1=GEO[n]['clip']
        s.pg.evaluate(f'()=>{{document.getElementById("i").style.transform="scale({key[1]})"}}')
        a=np.array(Image.open(io.BytesIO(s.pg.screenshot(clip={'x':x0,'y':y0,'width':x1-x0,'height':y1-y0}))).convert('RGB')).astype(np.float32)
        s.cache[key]=a;return a
def scene_of(f):
    """list of (name, weight, t) active at frame f"""
    out=[]
    names=['COP','D0','ARGS']
    allsc=['SIG','COP','D0','ARGS','T1']
    for i,n in enumerate(allsc):
        s,c=SC[n]['s'],SC[n]['n']
        if s<=f<s+c:
            w=1.0
            if i>0 and f<s+OV: w=(f-s)/OV          # entra
            if i<len(allsc)-1 and f>=s+c-OV: w=1-(f-(s+c-OV))/OV   # esce
            out.append((n,w,(f-s)/30))
    return out
def old_crop(frame_idx,n):
    x0,y0,x1,y1=GEO[n]['clip']
    r=subprocess.run(['ffmpeg','-v','error','-i',V,'-vf',f'select=eq(n\\,{frame_idx}),crop={x1-x0}:{y1-y0}:{x0}:{y0}','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True)
    return np.frombuffer(r.stdout,np.uint8).reshape(y1-y0,x1-x0,3).astype(np.float32)
