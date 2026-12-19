from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np
F='/root/.fonts/'
def font(name,size): return ImageFont.truetype(F+name,size)
BRI='BricolageGrotesque-ExtraBold.ttf'; FIGB='Figtree-Bold.ttf'; FIGS='Figtree-SemiBold.ttf'; FIGR='Figtree-Regular.ttf'; FIGX='Figtree-ExtraBold.ttf'
NAVY=(11,21,48); BLUE=(32,96,175); YEL=(255,230,0)
LOGO=Image.open('/tmp/claude-0/s/068743447086/scratchpad/w/logo.png').convert('RGBA')
def wrap(draw,text,fnt,maxw):
    words=text.split(' ');lines=[];cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if draw.textlength(t,font=fnt)<=maxw: cur=t
        else: lines.append(cur);cur=w
    if cur: lines.append(cur)
    return lines
_d=ImageDraw.Draw(Image.new('RGB',(10,10)))
def spaced(draw,xy,text,fnt,fill,sp=3):
    x,y=xy
    for ch in text:
        draw.text((x,y),ch,font=fnt,fill=fill); x+=draw.textlength(ch,font=fnt)+sp
def spaced_w(text,fnt,sp=3): return sum(_d.textlength(c,font=fnt)+sp for c in text)
def shadow(img,box,r=18,blur=22,off=(0,10),alpha=60):
    x0,y0,x1,y1=box
    sh=Image.new('RGBA',img.size,(0,0,0,0));d=ImageDraw.Draw(sh)
    d.rounded_rectangle((x0+off[0],y0+off[1],x1+off[0],y1+off[1]),r,fill=(90,100,120,alpha))
    sh=sh.filter(ImageFilter.GaussianBlur(blur))
    img.alpha_composite(sh)
def rich(draw,xy,text,fnt_r,fnt_b,fill,maxw,lh):
    """testo con etichetta in grassetto prima dei due punti; ritorna altezza"""
    x,y=xy
    if ':' in text[:60]:
        lab,rest=text.split(':',1); lab=lab+':'
    else: lab,rest='',text
    # riga per riga a mano: parole con font diverso
    words=[(w,fnt_b) for w in lab.split(' ') if w]+[(w,fnt_r) for w in rest.split(' ') if w]
    lines=[];cur=[];cw=0;sp=draw.textlength(' ',font=fnt_r)
    for w,f in words:
        wl=draw.textlength(w,font=f)
        if cur and cw+sp+wl>maxw: lines.append(cur);cur=[];cw=0
        cw+=(sp if cur else 0)+wl;cur.append((w,f))
    lines.append(cur)
    for i,l in enumerate(lines):
        cx=x
        for w,f in l:
            draw.text((cx,y+i*lh),w,font=f,fill=fill); cx+=draw.textlength(w,font=f)+sp
    return len(lines)*lh
def card_height(text,maxw,fs=40,lh=60):
    return rich(_d,(0,0),text,font(FIGR,fs),font(FIGB,fs),(0,0,0),maxw,lh)+44
