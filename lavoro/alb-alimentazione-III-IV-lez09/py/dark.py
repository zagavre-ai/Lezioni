# -*- coding: utf-8 -*-
from lib import *
from PIL import Image
CSSD="""
body{background:transparent}
.k{position:absolute;left:90px;top:56px;font:700 26px FigB;letter-spacing:.16em;color:#FFE600}
.foot{position:absolute;left:60px;bottom:22px;font:600 20px FigS;color:#9FB6E3;letter-spacing:.05em;text-transform:uppercase}
.h1{font:800 78px/1.08 Bri;color:#fff}
.sub{font:600 30px FigS;color:#C9D6F2}
.y{color:#FFE600}
"""
_lo={}
def bg_lo(t):
    # sfondo blu scuro animato a bassa risoluzione, poi ingrandito
    w,h=192,108
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    base=np.array([11,21,48],np.float32); top=np.array([20,44,110],np.float32)
    g=(yy/h)[...,None]*0.8
    img=base*(1-g)+np.array([14,28,70],np.float32)*g
    for k,(cx,cy,r,ph,sp) in enumerate([(0.2,0.3,0.45,0.0,0.07),(0.75,0.65,0.5,2.1,0.05),(0.5,0.9,0.4,4.2,0.06)]):
        x=(cx+0.18*math.sin(t*sp*2*math.pi+ph))*w; y=(cy+0.12*math.cos(t*sp*2*math.pi*1.3+ph))*h
        d=np.sqrt(((xx-x)/ (w*r))**2+((yy-y)/(h*r*1.6))**2)
        m=np.clip(1-d,0,1)**2*0.55
        img=img*(1-m[...,None])+np.array([32,96,175],np.float32)*m[...,None]
    return np.clip(img,0,255).astype(np.uint8)
def bg(t):
    return np.asarray(Image.fromarray(bg_lo(t)).resize((W,H),Image.BILINEAR))
class CompD:
    def __init__(self,states,total,xf=0.25,fade_in=0.35,fade_out=0.35,bgfn=bg):
        self.st=states; self.total=total; self.xf=xf; self.fi=fade_in; self.fo=fade_out; self.bgfn=bgfn; self.cache={}
    def get(self,k):
        v=self.st[k][1]
        if isinstance(v,str):
            if v not in self.cache:
                if len(self.cache)>3: self.cache.clear()
                self.cache[v]=np.asarray(Image.open(v).convert('RGBA'),dtype=np.float32)
            return self.cache[v]
        return v
    def frames(self):
        n=int(round(self.total*FPS)); idx=0; col=np.array([11,21,48],np.float32)
        for i in range(n):
            t=i/FPS
            while idx+1<len(self.st) and self.st[idx+1][0]<=t+1e-9: idx+=1
            fg=self.get(idx)
            if idx>0 and t-self.st[idx][0]<self.xf:
                al=(t-self.st[idx][0])/self.xf; al=al*al*(3-2*al)
                fg=self.get(idx-1)*(1-al)+fg*al
            b=self.bgfn(t).astype(np.float32)
            a=fg[...,3:4]/255.0
            f=b*(1-a)+fg[...,:3]*a
            g=1.0
            if self.fi>0 and t<self.fi: g=min(g,t/self.fi)
            if self.fo>0 and t>self.total-self.fo: g=min(g,max(0,(self.total-t)/self.fo))
            if g<1: f=f*g+col*(1-g)
            yield np.clip(f,0,255).astype(np.uint8)
def mix_audio(out,total,items,bed=None,bedgain=0.03):
    """items: [(wav, offset_s, gain)] -> wav 48k stereo di durata esatta total."""
    cmd=['ffmpeg','-y','-v','error']; fl=[]; lab=[]
    k=0
    for f,off,g in items:
        cmd+=['-i',f]; fl.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={int(off*1000)}|{int(off*1000)},volume={g}[x{k}]"); lab.append(f'[x{k}]'); k+=1
    if bed:
        fl.append(f"aevalsrc='{bedgain}*(sin(2*PI*220*t)+0.8*sin(2*PI*277.18*t)+0.7*sin(2*PI*329.63*t))*(0.6+0.4*sin(2*PI*0.1*t))|{bedgain}*(sin(2*PI*220.5*t)+0.8*sin(2*PI*277.5*t)+0.7*sin(2*PI*329.2*t))*(0.6+0.4*sin(2*PI*0.1*t+1))':s=48000:d={total:.3f}[bd]"); lab.append('[bd]')
    fl.append(''.join(lab)+f"amix=inputs={len(lab)}:normalize=0:duration=longest,apad=whole_dur={total:.3f},atrim=end={total:.3f}[o]")
    cmd+=['-filter_complex',';'.join(fl),'-map','[o]','-c:a','pcm_s16le','-ar','48000','-ac','2',out]
    r=subprocess.run(cmd,capture_output=True,text=True)
    if r.returncode: raise RuntimeError(r.stderr[-500:])
def run_dark(comp,out_mp4,log=None):
    cmd=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-']+enc_args(out_mp4)
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE,stderr=open(log or os.devnull,'w'))
    try:
        for f in comp.frames(): p.stdin.write(f.tobytes())
    finally:
        p.stdin.close(); r=p.wait()
    if r: raise RuntimeError('ffmpeg '+out_mp4)
