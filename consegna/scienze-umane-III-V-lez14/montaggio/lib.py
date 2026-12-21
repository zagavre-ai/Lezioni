import re, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1920,1080
FD='/home/user/Lezioni/kit/caratteri/'
_fc={}
def F(n,s):
    k=(n,s)
    if k not in _fc: _fc[k]=ImageFont.truetype(FD+n+'.ttf',s)
    return _fc[k]
NAVY=(11,21,48); BLUE=(32,96,175); YEL=(255,230,0); GRAY=(120,130,150); LINE=(222,226,234)
SHADOW=(90,100,125)
LOGO=Image.open('/tmp/claude-0/s/891877534189/scratchpad/b/logo.png').convert('RGBA'); LOGO=LOGO.resize((200,int(LOGO.height*200/LOGO.width)),Image.LANCZOS)
MATERIA='SCIENZE UMANE'
def tw(d,t,f): return d.textlength(t,font=f)
def spaced(d,xy,t,f,fill,sp=3):
    x,y=xy
    for ch in t:
        d.text((x,y),ch,font=f,fill=fill); x+=tw(d,ch,f)+sp
    return x
def wrap_runs(d,runs,maxw):
    """runs: [(text,font,fill)] -> lines of [(word,font,fill)]"""
    lines=[[]];x=0
    for t,f,c in runs:
        for i,w in enumerate(re.findall(r'\S+\s*',t)):
            ww=tw(d,w.rstrip(),f); sw=tw(d,w,f)
            if x+ww>maxw and lines[-1]:
                lines.append([]);x=0
            lines[-1].append((w,f,c)); x+=sw
    return lines
def draw_lines(d,x,y,lines,lh):
    for ln in lines:
        cx=x
        for w,f,c in ln:
            d.text((cx,y),w,font=f,fill=c); cx+=tw(d,w,f)
        y+=lh
    return y
def shadow_rect(img,box,r=22,blur=18,off=(0,10),alpha=70):
    sh=Image.new('RGBA',img.size,(0,0,0,0)); sd=ImageDraw.Draw(sh)
    x0,y0,x1,y1=box; sd.rounded_rectangle((x0+off[0],y0+off[1],x1+off[0],y1+off[1]),r,fill=SHADOW+(alpha,))
    sh=sh.filter(ImageFilter.GaussianBlur(blur)); img.alpha_composite(sh)
def base_white():
    im=Image.new('RGBA',(W,H),(255,255,255,255)); d=ImageDraw.Draw(im)
    im.alpha_composite(LOGO,(80,48)); d.line((80,124,1840,124),fill=LINE,width=2); d.line((80,980,1840,980),fill=LINE,width=2)
    return im
def footer(im,page):
    d=ImageDraw.Draw(im); f=F('Figtree-Bold',23)
    spaced(d,(80,1000),MATERIA,f,BLUE,4)
    t='Pagina %d'%page; spaced(d,(1840-sum(tw(d,c,f)+4 for c in t),1000),t,f,BLUE,4)
BOX=(1428,148,1840,457)
def webcam_frame(im,band=True):
    d=ImageDraw.Draw(im); x0,y0,x1,y1=BOX
    shadow_rect(im,BOX,22,20,(0,12),80)
    # fascia gialla
    bw,bh=430,112; b=Image.new('RGBA',(bw+40,bh+40),(0,0,0,0)); bd=ImageDraw.Draw(b)
    sh=Image.new('RGBA',b.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((20,28,20+bw,28+bh),12,fill=SHADOW+(90,)); sh=sh.filter(ImageFilter.GaussianBlur(10)); b.alpha_composite(sh)
    bd.rounded_rectangle((20,20,20+bw,20+bh),12,fill=YEL)
    bd.text((42,32),'Giorgio Mazzotti',font=F('BricolageGrotesque-ExtraBold',42),fill=NAVY)
    bd.text((42,84),'PROF. DI SCIENZE UMANE',font=F('Figtree-Bold',27),fill=NAVY)
    b=b.rotate(2.0,resample=Image.BICUBIC,expand=True)
    im.alpha_composite(b,(x0-22,y1+4))
    return im
def punch_hole(im):
    a=im.split()[3]; m=Image.new('L',im.size,255); ImageDraw.Draw(m).rounded_rectangle(BOX,22,fill=0)
    from PIL import ImageChops
    im.putalpha(ImageChops.multiply(a,m)); return im
def chips(im,words,y0=640):
    d=ImageDraw.Draw(im); d.text((1428,y0),'PAROLE CHIAVE',font=F('Figtree-Bold',26),fill=BLUE)
    y=y0+40
    for w in words[:5]:
        f=F('Figtree-SemiBold',32); ww=tw(d,w,f)
        if ww>400:
            f=F('Figtree-SemiBold',28);ww=tw(d,w,f)
        d.rounded_rectangle((1428,y,1428+ww+36,y+46),12,fill=(232,240,252)); d.text((1446,y+5),w,font=f,fill=NAVY); y+=56
def cards_layout(d,cards,maxw=1305,pad=24,fs=40,lh=54):
    out=[]
    fr=F('Figtree-Medium',fs); fb=F('Figtree-Bold',fs)
    for c in cards:
        lab,rest=(c.split(':',1)+[''])[:2] if ':' in c[:60] else ('',c)
        runs=([(lab+': ',fb,BLUE)] if lab else [])+[(rest.strip(),fr,NAVY)]
        lines=wrap_runs(d,runs,maxw-2*pad-30)
        out.append((lines,len(lines)*lh+2*pad))
    return out
def slide_img(title,cards,active,page,kw,prof=True,fs=40):
    im=base_white(); d=ImageDraw.Draw(im)
    tf=F('BricolageGrotesque-ExtraBold',64); lines=[title]
    if tw(d,title,tf)>1280:
        ws=title.split(); best=None
        for i in range(1,len(ws)):
            a,b=' '.join(ws[:i]),' '.join(ws[i:]); m=max(tw(d,a,tf),tw(d,b,tf))
            if best is None or m<best[0]: best=(m,[a,b])
        lines=best[1]
        tf=F('BricolageGrotesque-ExtraBold',56)
    y=146
    for l in lines: d.text((80,y),l,font=tf,fill=NAVY); y+=70 if len(lines)>1 else 78
    d.rounded_rectangle((80,y+6,165,y+12),3,fill=BLUE); y+=34
    L=cards_layout(d,cards,fs=fs); gap=22
    tot=sum(h for _,h in L)+gap*(len(L)-1)
    assert y+tot<=968,(title,y,tot)
    for i,(lines_,h) in enumerate(L):
        box=(80,y,1385,y+h); on=(active==i); dim=(active is not None and not on)
        shadow_rect(im,box,20,14,(0,8),50 if not dim else 28)
        d=ImageDraw.Draw(im)
        d.rounded_rectangle(box,20,fill=(255,255,255),outline=YEL if on else (205,212,225),width=7 if on else 2)
        if on: d.ellipse((102,y+h//2-10,122,y+h//2+10),fill=YEL,outline=NAVY,width=2)
        tl=[[ (w,f,(c if not dim else tuple(int(v*0.45+140) for v in c))) for w,f,c in ln] for ln in lines_]
        draw_lines(d,80+24+30,y+24,tl,54)
        y+=h+gap
    if prof: webcam_frame(im)
    chips(im,kw)
    footer(im,page)
    if prof: punch_hole(im)
    return im
