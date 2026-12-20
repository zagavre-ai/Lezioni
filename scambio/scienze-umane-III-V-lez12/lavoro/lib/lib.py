import os,math,re,json,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1920,1080
FD='/home/user/Lezioni/kit/caratteri/'
AS='/home/user/w/asset/'
NAVY=(11,21,48);BLUE=(32,96,175);YEL=(255,230,0);GREY=(238,240,244);GREY2=(201,208,220);MUTE=(91,100,120)
_F={}
def F(name,size):
    k=(name,size)
    if k not in _F:_F[k]=ImageFont.truetype(FD+name+'.ttf',size)
    return _F[k]
BR=lambda s:F('BricolageGrotesque-ExtraBold',s)
FR=lambda s:F('Figtree-Regular',s)
FM=lambda s:F('Figtree-Medium',s)
FB=lambda s:F('Figtree-Bold',s)
FX=lambda s:F('Figtree-ExtraBold',s)
def tw(t,f,sp=0):return f.getlength(t)+sp*len(t)
def spaced(d,xy,t,f,fill,sp=3):
    x,y=xy
    for ch in t:
        d.text((x,y),ch,font=f,fill=fill);x+=f.getlength(ch)+sp
    return x
def wrap(words,fontfn,maxw):
    # words: list of (text,bold)
    lines=[[]];x=0
    for w,b in words:
        f=fontfn(b);ww=f.getlength(w+' ')
        if x+ww-f.getlength(' ')>maxw and lines[-1]:
            lines.append([]);x=0
        lines[-1].append((w,b));x+=ww
    return lines
def shadow(im,box,r=22,blur=18,off=8,alpha=60):
    s=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(s)
    x0,y0,x1,y1=box;d.rounded_rectangle((x0,y0+off,x1,y1+off),r,fill=(60,70,90,alpha))
    s=s.filter(ImageFilter.GaussianBlur(blur));im.alpha_composite(s)
def logo(im,white=False):
    l=Image.open(AS+('logo_white.png' if white else 'logo_ink.png')).convert('RGBA');l=l.resize((200,66),Image.LANCZOS);im.alpha_composite(l,(78,46))
LABEL='SCIENZE UMANE'
def frame_white(label,title,page,kw=None,prof=True,foot=True):
    im=Image.new('RGBA',(W,H),(255,255,255,255));d=ImageDraw.Draw(im)
    logo(im);d.line((80,124,1840,124),fill=(227,231,238),width=2)
    if label:spaced(d,(80,152),label.upper(),FB(26),BLUE,4)
    if title:
        mw=1290 if prof else 1760
        f=BR(66);
        if tw(title,f)>mw:f=BR(54)
        lines=wrap([(w,False) for w in title.split()],lambda b:f,mw)
        y=200
        for ln in lines:
            d.text((80,y),' '.join(w for w,_ in ln),font=f,fill=NAVY);y+=f.size+6
        d.rounded_rectangle((80,y+16,165,y+22),3,fill=BLUE)
    if foot:
        d.line((80,981,1840,981),fill=(227,231,238),width=2)
        spaced(d,(80,1000),LABEL,FB(22),BLUE,4)
        if page:
            t='Pagina %d'%page;spaced(d,(1840-tw(t,FB(22),4),1000),t,FB(22),BLUE,4)
    if prof:
        shadow(im,(1428,148,1840,457),r=16,blur=14,off=10,alpha=70)
        tag(im)
        if kw:keywords(im,kw)
    return im
def tag(im):
    t=Image.new('RGBA',(430,115),(0,0,0,0));d=ImageDraw.Draw(t)
    d.rounded_rectangle((6,6,416,106),8,fill=YEL)
    d.text((26,18),'Giorgio Mazzotti',font=BR(36),fill=NAVY)
    d.text((26,66),'PROF. DI SCIENZE UMANE',font=FB(22),fill=NAVY)
    t=t.rotate(1.6,resample=Image.BICUBIC,expand=False)
    sh=Image.new('RGBA',im.size,(0,0,0,0));sh.paste((60,70,90,70),(1424,470),t.split()[3]);sh=sh.filter(ImageFilter.GaussianBlur(8));im.alpha_composite(sh)
    im.alpha_composite(t,(1424,462))
def keywords(im,kw):
    d=ImageDraw.Draw(im);y=640
    spaced(d,(1428,y),'PAROLE CHIAVE',FB(24),BLUE,4);y+=48
    for k in kw[:5]:
        f=FB(30);lines=wrap([(w,False) for w in k.split()],lambda b:f,380)
        d.ellipse((1430,y+12,1444,y+26),fill=BLUE)
        for ln in lines:
            d.text((1460,y),' '.join(w for w,_ in ln),font=f,fill=NAVY);y+=38
        y+=10
def lead(text):
    m=re.match(r'^([^:]{2,55}:)(\s.*)$',text)
    if m:
        ws=[(w,True) for w in m.group(1).split()]+[(w,False) for w in m.group(2).split()]
    else: ws=[(w,False) for w in text.split()]
    return ws
CARD_FS=40;CARD_LH=54;CARD_PAD=24
def card_lines(text,width,fs=CARD_FS):
    return wrap(lead(text),lambda b:(FB(fs) if b else FM(fs)),width-2*CARD_PAD-34)
def card_h(text,width,fs=CARD_FS):
    return len(card_lines(text,width,fs))*(fs+14)+2*CARD_PAD
def draw_card(im,x,y,width,text,state,fs=CARD_FS):
    # state: 'active','dim','hidden'
    lines=card_lines(text,width,fs);h=len(lines)*(fs+14)+2*CARD_PAD
    shadow(im,(x,y,x+width,y+h),r=18,blur=14,off=6,alpha=45 if state=='active' else 30)
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((x,y,x+width,y+h),18,fill=(255,255,255),outline=YEL if state=='active' else (227,231,238),width=5 if state=='active' else 2)
    col=NAVY if state in('active','plain') else (96,105,125)
    if state=='active':d.ellipse((x+22,y+h//2-9,x+40,y+h//2+9),fill=YEL,outline=(210,185,0),width=2)
    ty=y+CARD_PAD
    for ln in lines:
        cx=x+CARD_PAD+34
        for w,b in ln:
            f=FB(fs) if b else FM(fs)
            d.text((cx,ty),w,font=f,fill=BLUE if (b and state=='active') else col);cx+=f.getlength(w+' ')
        ty+=fs+14
    return h
def slide_states(label,title,page,cards,kw,intro=None,prof=True,x0=80,width=1305,top=330,bottom=962):
    """returns list of PNGs (RGBA) one per active card index, all cards on one slide"""
    out=[]
    for a in range(len(cards)):
        im=frame_white(label,title,page,kw,prof=prof)
        y=top
        if intro:
            d=ImageDraw.Draw(im);d.text((x0,y-6),intro,font=FM(30),fill=MUTE);y+=44
        for i,c in enumerate(cards):
            h=draw_card(im,x0,y,width,c,'active' if i==a else 'dim');y+=h+22
        out.append(im)
    return out
def pack(cards,width=1305,top=330,bottom=962,intro_h=0,maxn=3):
    groups=[];cur=[];hh=intro_h
    for c in cards:
        h=card_h(c,width)+22
        if cur and (len(cur)>=maxn or hh+h>bottom-top):groups.append(cur);cur=[];hh=0
        cur.append(c);hh+=h
    if cur:groups.append(cur)
    return groups
# ---------- scene engine ----------
def ease(a):a=max(0,min(1,a));return 1-(1-a)**3
class Sprite:
    def __init__(s,img,x,y,t0,t1=None,din=.4,anim='rise',variants=None):
        s.img,s.x,s.y,s.t0,s.t1,s.din,s.anim=img,x,y,t0,t1,din,anim;s.variants=variants or []
    def at(s,t):
        im=s.img
        for tv,iv in s.variants:
            if t>=tv:im=iv
        return im
_blob=None
def dark_bg(t):
    global _blob
    gx,gy=np.meshgrid(np.linspace(0,1,240),np.linspace(0,1,135))
    base=np.zeros((135,240,3),np.float32);base[:]=np.array([8,17,42])
    for (cx,cy,sp,ph,col,sg) in [(.2,.3,.11,0,(32,96,175),.09),(.75,.75,.08,2,(20,60,130),.12),(.6,.2,.13,4,(40,120,200),.05)]:
        x=cx+.12*math.sin(t*sp*2+ph);y=cy+.1*math.cos(t*sp*2.3+ph)
        g=np.exp(-(((gx-x)*1.78)**2+(gy-y)**2)/sg)[...,None]
        base+=g*np.array(col,np.float32)*.55
    im=Image.fromarray(np.clip(base,0,255).astype(np.uint8)).resize((W,H),Image.BILINEAR)
    return im
def white_bg(t):return None
def render_scene(path,dur,sprites,bg='dark',fade=(0.4,0.4),base=None,fps=30,fadecol=(255,255,255)):
    n=int(round(dur*fps))
    pr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-g','60','-r',str(fps),path],stdin=subprocess.PIPE)
    for i in range(n):
        t=i/fps
        if bg=='dark':fr=dark_bg(t).convert('RGBA')
        else:fr=(base.copy() if base is not None else Image.new('RGBA',(W,H),(255,255,255,255)))
        for s in sprites:
            if t<s.t0 or (s.t1 is not None and t>=s.t1):continue
            a=ease((t-s.t0)/s.din) if s.din else 1
            if s.t1 is not None and s.t1-t<.25: a=min(a,max(0,(s.t1-t)/.25))
            im=s.at(t);dy=int((1-a)*24) if s.anim=='rise' else 0
            if a<1:
                im=im.copy();al=im.getchannel('A').point(lambda v:int(v*a));im.putalpha(al)
            fr.alpha_composite(im,(int(s.x),int(s.y+dy))) if s.x>=0 and s.y+dy>=0 and s.x+im.width<=W and s.y+dy+im.height<=H else fr.paste(im,(int(s.x),int(s.y+dy)),im)
        fr=fr.convert('RGB')
        fi,fo=fade
        if fi and t<fi:fr=Image.blend(Image.new('RGB',(W,H),fadecol),fr,t/fi)
        if fo and t>dur-fo:fr=Image.blend(Image.new('RGB',(W,H),fadecol),fr,max(0,(dur-t)/fo))
        pr.stdin.write(fr.tobytes())
    pr.stdin.close();pr.wait()
    return n
def text_sprite(text,font,fill,maxw=None,sp=0,lh=None):
    if maxw:
        lines=[' '.join(w for w,_ in l) for l in wrap([(w,False) for w in text.split()],lambda b:font,maxw)]
    else:lines=[text]
    lh=lh or int(font.size*1.2)
    w=int(max(tw(l,font,sp) for l in lines))+8;im=Image.new('RGBA',(w,lh*len(lines)+8),(0,0,0,0));d=ImageDraw.Draw(im)
    for i,l in enumerate(lines):
        if sp:spaced(d,(0,i*lh),l,font,fill,sp)
        else:d.text((0,i*lh),l,font=font,fill=fill)
    return im
