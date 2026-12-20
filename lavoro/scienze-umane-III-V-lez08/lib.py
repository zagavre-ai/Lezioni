# -*- coding: utf-8 -*-
import os, subprocess, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
K='/home/user/Lezioni/kit/'
FD=K+'caratteri/'
W,H=1920,1080
NOTTE=(11,21,48); BLU=(32,96,175); GIALLO=(255,230,0); BIANCO=(255,255,255)
_f={}
def font(n,s):
    k=(n,s)
    if k not in _f: _f[k]=ImageFont.truetype(FD+n+'.ttf',s)
    return _f[k]
BR='BricolageGrotesque-ExtraBold'; FB='Figtree-Bold'; FR='Figtree-Regular'
def tw(t,f,track=0): return f.getlength(t)+track*len(t)
def text(d,xy,t,f,fill,track=0,anchor='la'):
    if not track: d.text(xy,t,font=f,fill=fill,anchor=anchor); return
    x,y=xy
    if anchor[0]=='m': x-=tw(t,f,track)/2
    if anchor[0]=='r': x-=tw(t,f,track)
    for ch in t:
        d.text((x,y),ch,font=f,fill=fill,anchor='l'+anchor[1]); x+=f.getlength(ch)+track
def wrap_rich(parts,size,maxw):
    toks=[(w,fnm) for t,fnm in parts for w in t.split()]
    lines=[];cur=[];cw=0
    for w,fnm in toks:
        f=font(fnm,size); ww=f.getlength(w); sp=f.getlength(' ')
        if cur and cw+sp+ww>maxw: lines.append(cur);cur=[];cw=0
        cw+=(sp if cur else 0)+ww; cur.append((w,fnm))
    if cur: lines.append(cur)
    return lines
def draw_lines(d,x,y,lines,size,fill,lh,center=None):
    for ln in lines:
        if center:
            tot=sum(font(fn,size).getlength(w)+font(fn,size).getlength(' ') for w,fn in ln)-font(ln[-1][1],size).getlength(' ')
            cx=center-tot/2
        else: cx=x
        for w,fnm in ln:
            f=font(fnm,size); d.text((cx,y),w,font=f,fill=fill); cx+=f.getlength(w)+f.getlength(' ')
        y+=lh
    return y
def shadow(img,box,r=24,off=(0,10),blur=22,alpha=60):
    sh=Image.new('RGBA',img.size,(0,0,0,0)); sd=ImageDraw.Draw(sh)
    x0,y0,x1,y1=box; sd.rounded_rectangle((x0+off[0],y0+off[1],x1+off[0],y1+off[1]),r,fill=(70,80,100,alpha))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
_L=None
def logo():
    global _L
    if _L is None: _L=Image.open(K+'modello_spagnolo/slide_1080p_esempio.png').convert('RGBA').crop((76,46,252,108))
    return _L
def base_white(page=None,label=None):
    img=Image.new('RGBA',(W,H),(255,255,255,255)); d=ImageDraw.Draw(img)
    img.paste(logo(),(76,46))
    d.line((80,124,1840,124),fill=(228,231,238),width=2); d.line((80,981,1840,981),fill=(228,231,238),width=2)
    text(d,(80,1011),'SCIENZE UMANE',font(FB,22),BLU,track=3,anchor='lm')
    if page: text(d,(1840,1011),'Pagina %d'%page,font(FB,22),BLU,track=2,anchor='rm')
    if label: text(d,(80,160),label.upper(),font(FB,26),BLU,track=4,anchor='lm')
    return img
def cam_frame(img):
    shadow(img,(1428,148,1840,457),r=14,off=(0,12),blur=18,alpha=85)
    d=ImageDraw.Draw(img); d.rounded_rectangle((1428,148,1840,457),14,fill=(235,238,244,255))
    b=Image.new('RGBA',(430,112),(0,0,0,0)); bd=ImageDraw.Draw(b)
    bd.rectangle((8,4,422,106),fill=GIALLO+(255,))
    text(bd,(30,40),'Giorgio Mazzotti',font(BR,34),NOTTE,anchor='lm')
    text(bd,(30,80),'PROF. DI SCIENZE UMANE',font(FB,20),NOTTE,track=1,anchor='lm')
    b=b.rotate(1.8,resample=Image.BICUBIC,expand=True)
    sh=Image.new('RGBA',img.size,(0,0,0,0)); sh.paste(b,(1424,470),b)
    a=sh.split()[3].filter(ImageFilter.GaussianBlur(10)).point(lambda v:int(v*0.35))
    g=Image.new('RGBA',img.size,(70,80,100,255)); g.putalpha(a)
    img.alpha_composite(g,(0,10)); img.alpha_composite(sh)
def slide(title,cards,lit,page,label,kw=None,size=40):
    img=base_white(page,label); cam_frame(img); d=ImageDraw.Draw(img)
    y=200
    for ln in wrap_rich([(title,BR)],62,1290):
        d.text((80,y),' '.join(w for w,_ in ln),font=font(BR,62),fill=NOTTE); y+=74
    d.rectangle((80,y+6,165,y+12),fill=BLU); y+=44
    maxw=1290-2*30-50; lh=int(size*1.5)
    blocks=[wrap_rich(([(p+' ',FB)] if p else [])+[(t,FR)],size,maxw) for p,t in cards]
    tot=sum(len(b)*lh+40 for b in blocks)+22*(len(blocks)-1)
    over=(y+tot)>965
    for i,ls in enumerate(blocks):
        h=len(ls)*lh+40; box=(80,y,1386,y+h); on=(lit==i); plain=(lit==-2)
        shadow(img,box,r=22,off=(0,8),blur=16,alpha=45 if on else 20); d=ImageDraw.Draw(img)
        d.rounded_rectangle(box,22,fill=(255,255,255,255),outline=GIALLO if on else (224,228,236),width=6 if on else 2)
        if on: d.ellipse((104,y+h/2-11,126,y+h/2+11),fill=GIALLO+(255,),outline=(200,170,0),width=1)
        draw_lines(d,150 if on else 110,y+20+(lh-size)//2-2,ls,size,NOTTE if (on or plain) else (118,128,150),lh)
        y+=h+22
    if kw:
        d=ImageDraw.Draw(img); ky=640
        text(d,(1428,ky),'PAROLE CHIAVE',font(FB,22),BLU,track=3,anchor='lm'); ky+=30
        for k in kw[:5]:
            fk=font(FB,30); w=fk.getlength(k)+44
            d.rounded_rectangle((1428,ky,1428+w,ky+50),25,fill=(255,247,170,255),outline=GIALLO,width=2)
            d.text((1450,ky+25),k,font=fk,fill=NOTTE,anchor='lm'); ky+=62
    return img,over
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
