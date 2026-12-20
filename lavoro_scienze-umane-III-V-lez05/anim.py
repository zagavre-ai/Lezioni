import os,sys,json,subprocess,math,re
sys.path.insert(0,'/home/user/work/b')
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
import lib
from lib import S,W,H,BLU,TEL,GIA,font,BRI,FB,FM,FR,FX,txt,tw,rr,wrap,parse
from trs import norm
VOX='/home/user/work/vox';os.makedirs(VOX,exist_ok=True)
PCS='/home/user/work/pieces'
TV={x['nome']:x['testo'] for x in json.load(open('/home/user/work/voci/testi_voci.json'))}
class Voice:
    """voce Kore: durata e tempi delle parole (da trascrizione); se manca, stima con segnaposto"""
    def __init__(s,name):
        s.name=name;s.text=TV[name];wav='%s/%s.wav'%(VOX,name);s.real=os.path.exists(wav);s.wav=wav if s.real else None
        s.ch=norm(s.text)
        if s.real:
            j='%s/%s.asr.json'%(VOX,name)
            if not os.path.exists(j):
                subprocess.run(['env','TELESIO_ASR=/tmp/asr','python3','/home/user/Lezioni/kit/tools/trascrivi.py',wav,'%s/%s.asr'%(VOX,name)],check=True,capture_output=True)
                os.replace('%s/%s.asr.json'%(VOX,name),j) if False else None
            d=json.load(open(j)) if os.path.exists(j) else None
            S_=[(t,w.strip()) for sg in d for t,w in sg['parole']]
            s.cs=''.join(norm(w) for t,w in S_);s.tm=[t for t,w in S_ for c in norm(w)]
            out=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',wav],capture_output=True,text=True).stdout
            s.dur=float(out)
        else:
            n=len(s.text.split());s.dur=n/2.55+0.5
    def t(s,phrase,after=0.0):
        p=norm(phrase)
        if s.real:
            m=[x.start() for x in re.finditer(re.escape(p),s.cs)]
            m=[i for i in m if s.tm[i]>=after-0.01]
            if m: return s.tm[m[0]]
            # fallback proporzionale
        i=s.ch.find(p)
        if i<0: raise KeyError((s.name,phrase))
        return i/len(s.ch)*(s.dur-0.5)+0.1
_bg=None
def bgdark():
    global _bg
    if _bg is None:
        w,h=2600,1500;a=np.zeros((h,w,3),np.float32);a[:]=(4,8,24)
        yy,xx=np.mgrid[0:h,0:w]
        for cx,cy,r,col,k in [(600,500,700,(14,50,120),1),(1900,400,600,(10,70,130),.9),(1500,1100,800,(8,35,95),1),(2200,1200,350,(90,50,30),.45),(300,1200,450,(20,40,110),.8)]:
            g=np.exp(-(((xx-cx)**2+(yy-cy)**2)/(2*r*r)))*k
            for c in range(3): a[:,:,c]+=g*col[c]*0.42
        _bg=np.clip(a,0,255).astype(np.uint8)
    return _bg
def bgframe(t):
    b=bgdark();ox=int(340+280*math.sin(t*0.28));oy=int(190+110*math.cos(t*0.21))
    return Image.fromarray(b[oy:oy+H,ox:ox+W].copy())
def newlayer():
    im=Image.new('RGBA',(W*S,H*S),(0,0,0,0));return im,ImageDraw.Draw(im)
def down(im): return im.resize((W,H),Image.LANCZOS)
def ease(x): x=max(0,min(1,x));return x*x*(3-2*x)
def render(name,dur,fn,fps=30):
    """fn(t)->(key,callable->PIL RGB). scrive PCS/name.mp4 (senza audio)"""
    n=round(dur*fps);out='%s/%s.mp4'%(PCS,name)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','%dx%d'%(W,H),'-r',str(fps),'-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-r',str(fps),out],stdin=subprocess.PIPE)
    lk=object();lb=None
    for i in range(n):
        k,mk=fn(i/fps)
        if k!=lk: lb=mk().tobytes();lk=k
        p.stdin.write(lb)
    p.stdin.close();p.wait()
    return dict(name=name,video=out,dur=n/fps)
