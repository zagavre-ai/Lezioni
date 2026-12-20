import os, math, subprocess, wave, json, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1920,1080
NAVY=(11,21,48); BLUE=(32,96,175); YEL=(255,230,0); WHITE=(255,255,255); GRAY=(120,128,145)
F='/root/.fonts/'
def font(kind,size):
    n={'t':'BricolageGrotesque-ExtraBold.ttf','r':'Figtree-Regular.ttf','b':'Figtree-Bold.ttf','m':'Figtree-Medium.ttf','x':'Figtree-ExtraBold.ttf','s':'Figtree-SemiBold.ttf'}[kind]
    return ImageFont.truetype(F+n,size)
def tw(d,t,f): return d.textlength(t,font=f)
def wrap(d,text,f,maxw):
    out=[]
    for para in text.split('\n'):
        cur=''
        for w in para.split(' '):
            t=(cur+' '+w).strip()
            if tw(d,t,f)<=maxw or not cur: cur=t
            else: out.append(cur); cur=w
        out.append(cur)
    return out
_dd=ImageDraw.Draw(Image.new('RGB',(10,10)))
def shadow(img,box,r=24,blur=14,off=(0,8),alpha=70):
    x0,y0,x1,y1=box
    pad=blur*3
    s=Image.new('RGBA',(x1-x0+2*pad,y1-y0+2*pad),(0,0,0,0))
    ImageDraw.Draw(s).rounded_rectangle((pad,pad,pad+x1-x0,pad+y1-y0),r,fill=(90,98,115,alpha))
    s=s.filter(ImageFilter.GaussianBlur(blur))
    img.alpha_composite(s,(x0-pad+off[0],y0-pad+off[1])) if img.mode=='RGBA' else img.paste(s,(x0-pad+off[0],y0-pad+off[1]),s)
def rgba(): return Image.new('RGBA',(W,H),(0,0,0,0))
def white(): return Image.new('RGBA',(W,H),(255,255,255,255))
def ctext(d,cx,y,t,f,fill): d.text((cx-tw(d,t,f)/2,y),t,font=f,fill=fill)
def alpha_mul(im,a):
    if a>=1: return im
    im=im.copy(); al=im.getchannel('A').point(lambda v:int(v*a)); im.putalpha(al); return im
# audio
SR=48000
def load_wav(path,dur=None):
    a=subprocess.run(['ffmpeg','-v','error','-i',path,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    x=np.frombuffer(a,np.float32).reshape(-1,2).copy()
    return x
def save_wav(path,x):
    x=np.clip(x,-1,1); y=(x*32767).astype('<i2')
    with wave.open(path,'wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(y.tobytes())
def fade(x,fi=0,fo=0):
    x=x.copy(); n=len(x)
    if fi: k=min(int(fi*SR),n); x[:k]*=np.linspace(0,1,k)[:,None]
    if fo: k=min(int(fo*SR),n); x[n-k:]*=np.linspace(1,0,k)[:,None]
    return x
def place(buf,x,t,gain=1.0):
    i=int(round(t*SR)); j=min(i+len(x),len(buf))
    if j>i: buf[i:j]+=x[:j-i]*gain
def frames(t): return int(round(t*30))
