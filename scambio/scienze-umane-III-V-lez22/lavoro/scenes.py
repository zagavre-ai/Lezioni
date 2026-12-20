from gfx import *
from dati import *
def cover(t,with_cam=False,anim=True,args=True,extra=None):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    p=lambda a,b: ease((t-a)/b)
    d.text((110,150),MATERIA.upper(),font=F('b',44),fill=YEL)
    tt=wrap(TITOLO,F('t',140),1260)
    for i,l in enumerate(tt):
        a=p(0.3+0.2*i,0.6); d.text((110,215+i*160+(1-a)*30),l,font=F('t',140),fill=WHITE+(int(255*a),))
    yb=215+len(tt)*160+10
    d.rectangle((110,yb,110+int(560*p(0.8,0.8)),yb+10),fill=YEL)
    for i,a_ in enumerate(ARGOMENTI if args else []):
        a=p(1.2+0.25*i,0.5); y=yb+60+i*84
        d.rounded_rectangle((110,y,1330,y+68),18,fill=(255,255,255,int(34*a)),outline=(255,255,255,int(90*a)),width=2)
        d.text((140,y+34),f"{i+1}",font=F('t',40),fill=YEL+(int(255*a),),anchor='lm')
        d.text((200,y+34),a_,font=F('b',36),fill=WHITE+(int(255*a),),anchor='lm')
    if extra: d.text((110,yb+70),extra,font=F('t',110),fill=YEL)
    if with_cam:
        shadow(im,(1428,148,1840,457),6,20,(0,10),(0,0,20),140); d=ImageDraw.Draw(im)
        d.rectangle((1428,148,1840,457),fill=(30,45,85,255))
        d.rectangle((1428,457,1840,537),fill=YEL)
        d.text((1634,474),DOCENTE_NOME,font=F('x',30),fill=NIGHT,anchor='ma')
        d.text((1634,508),DOCENTE_RUOLO,font=F('b',24),fill=NIGHT,anchor='ma')
    return im

# ---------------------------------------------------------------- scene Kore (RGBA su sfondo animato)
import re, json, os
def sentences(text): return re.split(r'(?<=[.?!])\s+',text)
def A(c,a): return tuple(c[:3])+(int(max(0,min(255,a*255))),)
def put(im,layer): im.alpha_composite(layer)
def rise(t,t0,d=0.5): return ease((t-t0)/d)
def text_block(draw,x,y,w,text,kind,size,fill,lh=None,anchor='l'):
    f=F(kind,size); lh=lh or int(size*1.3); ls=wrap(text,f,w)
    for i,l in enumerate(ls):
        if anchor=='m': draw.text((x+w/2,y+i*lh),l,font=f,fill=fill,anchor='ma')
        else: draw.text((x,y+i*lh),l,font=f,fill=fill)
    return len(ls)*lh
def card(im,box,parts,a=1.0,lit=False,dy=0,fill=WHITE,border=(205,214,232),pad=(30,22),tcol=NIGHT):
    """parts=[(text,kind,size,color_or_None)]; restituisce altezza se box h=None"""
    x0,y0,x1,y1=box; w=x1-x0-2*pad[0]
    # altezza
    hh=pad[1]*2
    for t,k,s,c in parts: hh+=len(wrap(t,F(k,s),w))*int(s*1.3)+6
    if y1 is None: y1=y0+hh
    box=(x0,y0+int(dy),x1,y1+int(dy))
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    shadow(lay,box,22,16,(0,8),(0,0,25),int(110*a))
    d=ImageDraw.Draw(lay)
    d.rounded_rectangle(box,22,fill=A(fill,a),outline=A(YEL if lit else border,a),width=8 if lit else 3)
    yy=box[1]+pad[1]
    for t,k,s,c in parts:
        f=F(k,s)
        for l in wrap(t,f,w):
            d.text((box[0]+pad[0],yy),l,font=f,fill=A(c or tcol,a)); yy+=int(s*1.3)
        yy+=6
    put(im,lay); return y1-y0
def header(im,label,title,a=1.0):
    d=ImageDraw.Draw(im)
    d.text((110,62),label.upper(),font=F('b',34),fill=A(YEL,a))
    tl=wrap(title,F('t',70),1700)
    for i,l in enumerate(tl): d.text((110,106+i*80),l,font=F('t',70),fill=A(WHITE,a))
    return 106+len(tl)*80
def arrow(im,p0,p1,a=1.0,col=YEL):
    d=ImageDraw.Draw(im); d.line([p0,p1],fill=A(col,a),width=8)
    ang=math.atan2(p1[1]-p0[1],p1[0]-p0[0]); L=26
    pts=[p1,(p1[0]-L*math.cos(ang-0.5),p1[1]-L*math.sin(ang-0.5)),(p1[0]-L*math.cos(ang+0.5),p1[1]-L*math.sin(ang+0.5))]
    d.polygon(pts,fill=A(col,a))
class Beats:
    def __init__(s,name,words_t=None,total=None,lead=0.0):
        s.name=name; s.text=[v for v in json.load(open('/home/user/w/build/testi_voci.json')) if v['nome']==name][0]['testo']
        s.ss=sentences(s.text); n=sum(len(x) for x in s.ss); acc=0; s.frac=[]
        for x in s.ss: s.frac.append(acc/n); acc+=len(x)+1
        s.lead=lead; s.words=words_t; s.dur=total
    def T(s,i):
        i=max(0,min(i,len(s.ss)))
        if i>=len(s.ss): return s.lead+s.dur
        fr=s.frac[i]
        if s.words:
            k=int(fr*len(s.words)); return s.lead+s.words[k]
        return s.lead+fr*s.dur
    def cur(s,t):
        c=-1
        for i in range(len(s.ss)):
            if t>=s.T(i): c=i
        return c
