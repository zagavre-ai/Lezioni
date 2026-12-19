import numpy as np,cv2,math
from gfx import *
from gfx import _d
FPS=30
def bg_dark(t):
    h,w=135,240
    y,x=np.mgrid[0:h,0:w].astype(np.float32)
    base=np.zeros((h,w,3),np.float32)
    g=y/h
    base[...,0]=11+g*8; base[...,1]=21+g*20; base[...,2]=48+g*40
    for k,(cx,cy,r,col,sp) in enumerate([(0.2,0.3,0.45,(40,90,190),0.11),(0.8,0.7,0.5,(32,96,175),0.08),(0.55,0.15,0.3,(255,230,0),0.06)]):
        px=w*(cx+0.12*math.sin(t*sp*6.28+k*2)); py=h*(cy+0.12*math.cos(t*sp*6.28*1.3+k))
        d=np.sqrt(((x-px)/w)**2+((y-py)/w)**2)
        a=np.clip(1-d/r,0,1)**2*(0.30 if k<2 else 0.07)
        for c in range(3): base[...,c]=base[...,c]*(1-a)+col[c]*a
    return cv2.resize(np.clip(base,0,255).astype(np.uint8),(1920,1080),interpolation=cv2.INTER_CUBIC)
WHITE=np.full((1080,1920,3),255,np.uint8)
class El:
    """elemento RGBA con tempi di comparsa/scomparsa"""
    def __init__(s,img,x,y,t_in=0,t_out=None,fade=0.3,slide=0):
        a=np.array(img.convert('RGBA')); s.rgb=a[...,:3].astype(np.float32); s.a=(a[...,3:]/255.0).astype(np.float32)
        s.x,s.y,s.t_in,s.t_out,s.fade,s.slide=x,y,t_in,t_out,fade,slide
        s.h,s.w=a.shape[:2]
    def alpha_at(s,t):
        if t<s.t_in: return 0
        a=min(1,(t-s.t_in)/s.fade) if s.fade>0 else 1
        if s.t_out is not None:
            if t>=s.t_out+s.fade: return 0
            if t>=s.t_out: a=min(a,1-(t-s.t_out)/s.fade)
        return a
def render(frames,els,dark=True,dissolve=None):
    """genera i fotogrammi 1080p della scena"""
    for f in range(frames):
        t=f/FPS
        fr=(bg_dark(t) if dark else WHITE).copy()
        for e in els:
            k=e.alpha_at(t)
            if k<=0: continue
            dy=int(e.slide*(1-min(1,(t-e.t_in)/max(e.fade,1e-3)))) if e.slide else 0
            y0=e.y+dy; x0=e.x
            ya,yb=max(0,y0),min(1080,y0+e.h); xa,xb=max(0,x0),min(1920,x0+e.w)
            if yb<=ya or xb<=xa: continue
            sub=fr[ya:yb,xa:xb].astype(np.float32)
            rgb=e.rgb[ya-y0:yb-y0,xa-x0:xb-x0]; al=e.a[ya-y0:yb-y0,xa-x0:xb-x0]*k
            fr[ya:yb,xa:xb]=(sub*(1-al)+rgb*al).astype(np.uint8)
        yield fr
def text_img(lines,fnt,fill,sp=0,lh=None,w=None):
    lh=lh or int(fnt.size*1.35)
    W=w or int(max(_d.textlength(l,font=fnt) for l in lines))+10
    im=Image.new('RGBA',(W,lh*len(lines)+10),(0,0,0,0));d=ImageDraw.Draw(im)
    for i,l in enumerate(lines): d.text((0,i*lh),l,font=fnt,fill=fill)
    return im
def panel(w,h,fill=(255,255,255,255),outline=None,r=22,ow=0,shadow_on=True):
    im=Image.new('RGBA',(w+80,h+90),(0,0,0,0))
    if shadow_on:
        sh=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(sh).rounded_rectangle((40,50,40+w,50+h),r,fill=(0,0,0,90));im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    ImageDraw.Draw(im).rounded_rectangle((40,40,40+w,40+h),r,fill=fill,outline=outline,width=ow)
    return im
def logo_white(w=200):
    l=LOGO.resize((w,int(w*LOGO.height/LOGO.width)),Image.LANCZOS)
    a=np.array(l);m=a[...,3:]; out=np.concatenate([np.full_like(a[...,:3],255),m],2)
    return Image.fromarray(out)
def frame_dark(kicker=None,page=None):
    """cornice fissa delle schede blu: logo bianco in alto, piè di pagina"""
    im=Image.new('RGBA',(1920,1080),(0,0,0,0));d=ImageDraw.Draw(im)
    im.alpha_composite(logo_white(172),(80,48))
    if kicker: spaced(d,(80,148),kicker.upper(),font(FIGB,24),(150,190,255),4)
    spaced(d,(80,1000),'PSICOLOGIA',font(FIGB,22),(170,195,235),4)
    return im
