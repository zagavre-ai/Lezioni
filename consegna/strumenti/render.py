import sys,re,json,subprocess,numpy as np
sys.path.insert(0,'/tmp/claude-0/s/546421751065/scratchpad/work/tools')
import lay

from PIL import Image,ImageDraw
BASE='/tmp/claude-0/s/546421751065/scratchpad/work/letteratura-V-lez05/'
RW,RH=1348,656; OX,OY=56,289; CX,CY=12,12
def clusters(f,off):
    t=[float(x)+off for x in open(BASE+f)]
    g=[]
    for x in t:
        if g and x-g[-1][-1]<0.6: g[-1].append(x)
        else: g.append([x])
    return [(a[0],a[-1]) for a in g]
CL=clusters('sc1.txt',640)+clusters('sc2.txt',2000)
def slides():
    out=[]
    for f in ['match0.txt','match.txt']:
        for l in open(BASE+f):
            m=re.match(r'([\d.]+) ([\d.]+) (\d+) (\d+)',l)
            a,b,n,e=float(m[1]),float(m[2]),int(m[3]),int(m[4]); y0=int(re.search(r'\((\d+), (\d+),',l)[2])
            if e>1500 or n in (114,52): continue
            if not (1190<a<1680 or 2430<a<2610 or 2655<a<3210): continue
            if any(o[:3]==(a,b,n) for o in out): continue
            out.append((a,b,n,y0))
    return out
def near(t):
    return min(CL,key=lambda c:abs((c[0]+c[1])/2-t))
def template(top):
    S=4
    im=Image.new('RGBA',(RW*S,RH*S),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((4*S,(top-289)*S,(4+1340)*S,(940-289)*S),radius=22*S,fill=(255,255,255,255),outline=(255,230,0,255),width=4*S)
    return im.resize((RW,RH),Image.LANCZOS)
TPLS={}
def tpl(top):
    if top not in TPLS: TPLS[top]=np.array(template(top))
    return TPLS[top]
def screen_frame(sc,u,H,hold=(0.15,0.12)):
    """u in [0,1] progress; ritorna array CHxCW"""
    img=sc['img']; w,h=img.size
    can=Image.new('RGB',(lay.CW,H),'white')
    x=(lay.CW-w)//2
    if h<=H:
        can.paste(img,(x,(H-h)//2))
    else:
        a,b=hold; v=min(1,max(0,(u-a)/(1-a-b))); v=v*v*(3-2*v)*0.5+v*0.5
        y=int(round((h-H)*v))
        can.paste(img.crop((0,y,w,y+H)),(x,0))
    return np.array(can)
class Slide:
    def __init__(s,n,t0,t1,y0):
        s.n=n;s.t0=t0;s.t1=t1;s.top=y0-4;s.H=940-s.top-16
        s.screens,s.info=lay.lay_slide(lay.load(BASE+f'px/ppt/media/image{n}.jpg'))
        D=t1-t0
        wts=[max(300,sc['img'].height) for sc in s.screens]
        if len(s.screens)>1: wts[0]*=1.3
        tot=sum(wts); s.bounds=[0]; 
        for w in wts: s.bounds.append(s.bounds[-1]+w/tot*D)
    def frame(s,t):
        arr=tpl(s.top).copy()
        c=s.content(t)
        y=s.top-289+12
        arr[y:y+s.H,CX:CX+lay.CW,:3]=c
        return arr
    def content(s,t):
        D=s.t1-s.t0; tt=min(max(t-s.t0,0),D)
        k=len(s.screens)
        for i in range(k):
            if tt<=s.bounds[i+1]+1e-9 or i==k-1:
                a,b=s.bounds[i],s.bounds[i+1]
                u=(tt-a)/max(1e-6,b-a)
                f=screen_frame(s.screens[i],u,s.H)
                if i>0 and tt-a<0.4:
                    p=screen_frame(s.screens[i-1],1.0,s.H); al=(tt-a)/0.4
                    f=(p*(1-al)+f*al).astype(np.uint8)
                elif i<k-1 and b-tt<0.4:
                    nx=screen_frame(s.screens[i+1],0.0,s.H); al=1-(b-tt)/0.4
                    f=(f*(1-al)+nx*al).astype(np.uint8)
                return f
DIS=json.load(open(BASE+'dis.json'))
def grab(t):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',BASE+'orig.mp4','-frames:v','1','-vf','crop=%d:%d:%d:%d'%(RW,RH,OX,OY),'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True)
    return np.frombuffer(r.stdout,np.uint8).reshape(RH,RW,3)
def over_white(arr):
    a=arr[:,:,3:].astype(np.float32)/255
    return (arr[:,:,:3]*a+255*(1-a)).astype(np.float32)
def build(qi):
    import seqs as seqsmod
    seq=seqsmod.seqs[qi]; wins=DIS[qi]
    mids=[(a+b)/2 for a,b in wins]
    sl=[Slide(n,mids[i],mids[i+1],y0) for i,(a,b,n,y0) in enumerate(seq)]
    return sl,wins
def render(qi,K0,K1,out_pipe,fps=30):
    sl,wins=build(qi)
    Ein=grab(wins[0][0]-0.07).astype(np.float32); Eout=grab(wins[-1][1]+0.07).astype(np.float32)
    N=int(round((K1-K0)*fps)); blank=np.zeros((RH,RW,4),np.uint8).tobytes()
    for fi in range(N):
        t=K0+fi/fps
        if t<=wins[0][0] or t>=wins[-1][1]: out_pipe.write(blank); continue
        idx=0
        for i,s in enumerate(sl):
            if t>=s.t0: idx=i
        s=sl[idx]
        fr=s.frame(t)
        if idx<len(sl)-1:
            a,b=wins[idx+1]
            if t>a:
                w=min(1,(t-a)/max(b-a,0.03)); fr=blend(fr,sl[idx+1].frame(t),w)
        a0,b0=wins[0]
        if t<b0:
            w=(t-a0)/max(b0-a0,0.03); rgb=(1-w)*Ein+w*over_white(fr)
            fr=np.dstack([np.clip(rgb,0,255).astype(np.uint8),np.full((RH,RW),255,np.uint8)])
        aN,bN=wins[-1]
        if t>aN:
            w=(t-aN)/max(bN-aN,0.03); rgb=(1-w)*over_white(fr)+w*Eout
            fr=np.dstack([np.clip(rgb,0,255).astype(np.uint8),np.full((RH,RW),255,np.uint8)])
        out_pipe.write(fr.tobytes())
    return sl
def blend(a,b,w):
    fa=a.astype(np.float32); fb=b.astype(np.float32)
    pa=fa[:,:,:3]*fa[:,:,3:]/255; pb=fb[:,:,:3]*fb[:,:,3:]/255
    al=fa[:,:,3:]*(1-w)+fb[:,:,3:]*w
    p=pa*(1-w)+pb*w
    rgb=np.where(al>0,p/np.maximum(al,1)*255,255)
    return np.concatenate([np.clip(rgb,0,255),al],2).astype(np.uint8)
