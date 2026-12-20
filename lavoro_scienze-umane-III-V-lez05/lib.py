import os,re
from PIL import Image,ImageDraw,ImageFont,ImageFilter
F='/home/user/Lezioni/kit/caratteri/'
S=2  # supersampling
BLU='#0B1530'; TEL='#2060AF'; GIA='#FFE600'
W,H=1920,1080
_fc={}
def font(name,px):
    k=(name,px)
    if k not in _fc: _fc[k]=ImageFont.truetype(F+name,int(px*S))
    return _fc[k]
BRI='BricolageGrotesque-ExtraBold.ttf'; FB='Figtree-Bold.ttf'; FM='Figtree-Medium.ttf'; FR='Figtree-Regular.ttf'; FX='Figtree-ExtraBold.ttf'
LOGO=Image.open('/home/user/work/logo.png').convert('RGBA')
def lg(w):
    import cairosvg,io
    return Image.open(io.BytesIO(cairosvg.svg2png(url='/home/user/Lezioni/kit/docenti/Telesio_logo_blu.svg',output_width=int(w*S)))).convert('RGBA')
LOGO_B=lg(165)
def lgw(w):
    import cairosvg,io
    s=open('/home/user/Lezioni/kit/docenti/Telesio_logo_blu.svg').read().replace('#2060AF','#FFFFFF')
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(),output_width=int(w*S)))).convert('RGBA')
def new(bg='white'): 
    im=Image.new('RGB',(W*S,H*S),bg); return im,ImageDraw.Draw(im)
def fin(im): return im.resize((W,H),Image.LANCZOS)
def rr(d,box,r,fill=None,outline=None,width=0):
    x0,y0,x1,y1=[v*S for v in box]
    d.rounded_rectangle((x0,y0,x1,y1),radius=r*S,fill=fill,outline=outline,width=int(width*S))
def txt(d,xy,s,fnt,fill=BLU,anchor='la',sp=0):
    x,y=xy
    if sp:
        for ch in s:
            d.text((x*S,y*S),ch,font=fnt,fill=fill,anchor=anchor); x+=fnt.getlength(ch)/S+sp
        return x
    d.text((x*S,y*S),s,font=fnt,fill=fill,anchor=anchor)
def tw(s,fnt,sp=0): return fnt.getlength(s)/S+sp*len(s)
def shadow(im,box,r,blur=22,off=10,alpha=60):
    x0,y0,x1,y1=[v*S for v in box]
    m=Image.new('L',im.size,0);dd=ImageDraw.Draw(m)
    dd.rounded_rectangle((x0,y0+off*S,x1,y1+off*S),radius=r*S,fill=alpha)
    m=m.filter(ImageFilter.GaussianBlur(blur*S))
    im.paste(Image.new('RGB',im.size,(70,80,100)),(0,0),m)
def wrap(runs,maxw,fb,fr):
    """runs: [(text,bold)] -> righe [[(word,bold)]]"""
    toks=[]
    for t,b in runs:
        for w in t.split(' '):
            if w: toks.append((w,b))
    lines=[];cur=[];cw=0
    sp=fr.getlength(' ')/S
    for w,b in toks:
        f=fb if b else fr
        l=f.getlength(w)/S
        if cur and cw+sp+l>maxw: lines.append(cur);cur=[(w,b)];cw=l
        else: cw+= (sp if cur else 0)+l;cur.append((w,b))
    if cur: lines.append(cur)
    return lines
def parse(s):
    out=[];b=False
    for p in re.split(r'(\*\*)',s):
        if p=='**': b=not b
        elif p: out.append((p,b))
    return out
def header(im,d,label,title,page,materia='SCIENZE UMANE',title_w=1300):
    im.paste(LOGO_B,(80*S,50*S),LOGO_B)
    d.line((80*S,124*S,1840*S,124*S),fill='#E3E7EE',width=S)
    if label: txt(d,(80,148),label.upper(),font(FB,25),TEL,sp=3.2)
    if title:
        f=font(BRI,64);lines=[title] if tw(title,f)<=title_w else None
        if lines is None:
            ws=title.split(' ');l1=[];
            while ws and tw(' '.join(l1+[ws[0]]),f)<=title_w: l1.append(ws.pop(0))
            lines=[' '.join(l1),' '.join(ws)]
        y=208
        for ln in lines: txt(d,(80,y),ln,f,BLU); y+=74
        rr(d,(80,y+4,165,y+9),3,fill=TEL)
        return y+34
    return 250
    
def footer(d,page,materia='SCIENZE UMANE'):
    d.line((80*S,981*S,1840*S,981*S),fill='#E3E7EE',width=S)
    txt(d,(80,1001),materia,font(FB,22),TEL,sp=3)
    s='Pagina %d'%page;f=font(FB,22);w=tw(s,f,3)
    txt(d,(1840-w,1001),s,f,TEL,sp=3)
def band(im,d,nome='Giorgio Mazzotti',ruolo='PROF. DI SCIENZE UMANE'):
    """fascia gialla leggermente inclinata sotto il riquadro"""
    bw,bh=420,112
    b=Image.new('RGBA',(bw*S+60*S,bh*S+60*S),(0,0,0,0));bd=ImageDraw.Draw(b)
    sh=Image.new('L',b.size,0);ImageDraw.Draw(sh).rounded_rectangle((30*S,38*S,(30+bw)*S,(38+bh)*S),radius=6*S,fill=70)
    sh=sh.filter(ImageFilter.GaussianBlur(9*S))
    b.paste(Image.new('RGBA',b.size,(70,80,100,255)),(0,0),sh)
    bd.rounded_rectangle((30*S,30*S,(30+bw)*S,(30+bh)*S),radius=6*S,fill=GIA)
    bd.text((56*S,50*S),nome,font=font(BRI,36),fill=BLU)
    bd.text((56*S,98*S),ruolo,font=font(FB,21),fill=BLU)
    b=b.rotate(2,resample=Image.BICUBIC,center=(b.width/2,b.height/2))
    im.paste(b,(1428*S-30*S+2*S,(466-30)*S),b)
CAM=(1428,148,412,309)
def camframe(im,d):
    shadow(im,(1428,148,1840,457),14,blur=14,off=10,alpha=85)
    rr(d,(1428,148,1840,457),14,fill='#D8DCE4')
def keywords(im,d,kws):
    if not kws: return
    y=640
    txt(d,(1428,y),'PAROLE CHIAVE',font(FB,22),TEL,sp=3);y+=44
    f=font(FB,28)
    for k in kws[:5]:
        w=tw(k,f)+36
        rr(d,(1428,y,1428+w,y+46),23,fill='#EEF3FA',outline='#C9D6EA',width=2)
        txt(d,(1428+18,y+6),k,f,BLU); y+=56
def card_h(runs,maxw,fs=40):
    fb=font(FB,fs);fr=font(FM,fs)
    ln=wrap(runs,maxw,fb,fr);return ln,len(ln)*52+44
def draw_card(im,d,x,y,w,lines,h,state,fs=40):
    """state: 'on' (acceso), 'off' (attenuato), 'plain'"""
    fb=font(FB,fs);fr=font(FM,fs)
    if state=='on':
        shadow(im,(x,y,x+w,y+h),18,blur=12,off=6,alpha=70)
        rr(d,(x,y,x+w,y+h),18,fill='white',outline=GIA,width=7)
        d.ellipse(((x+22)*S,(y+h/2-11)*S,(x+44)*S,(y+h/2+11)*S),fill=GIA,outline=BLU,width=2*S)
        col=BLU
    else:
        rr(d,(x,y,x+w,y+h),18,fill='#F4F6FA',outline='#DCE3EF',width=2)
        col='#5F6B86' if state=='off' else BLU
    ty=y+22;tx=x+66
    for ln in lines:
        cx=tx
        for wd,b in ln:
            f=fb if b else fr
            txt(d,(cx,ty),wd,f,col);cx+=tw(wd+' ',f)
        ty+=52
CARD_W=1305-66-30
def layout_cards(cards,maxh=600,gap=18,maxn=3):
    """suddivide le card in sotto-slide: max 3 card e altezza <= maxh. ritorna lista di liste di indici"""
    subs=[];cur=[];hh=0
    for i,c in enumerate(cards):
        _,h=card_h(parse(c),CARD_W)
        if cur and (len(cur)>=maxn or hh+gap+h>maxh): subs.append(cur);cur=[];hh=0
        hh+=(gap if cur else 0)+h;cur.append(i)
    if cur: subs.append(cur)
    return subs
def slide(label,title,cards,active,page,kws=None,cam=True,materia='SCIENZE UMANE'):
    im,d=new()
    y0=header(im,d,label,title,page)
    footer(d,page,materia)
    if cam:
        camframe(im,d);band(im,d);keywords(im,d,kws)
    y=max(y0,372);gap=18
    for i,c in enumerate(cards):
        ln,h=card_h(parse(c),CARD_W)
        draw_card(im,d,80,y,1305,ln,h,'on' if i==active else ('plain' if active=='plain' else 'off'))
        y+=h+gap
    return fin(im)

TITOLO="LO SGUARDO ANTROPOLOGICO SU PARENTELA, FAMIGLIA, GENERE"
ARGS=["La parentela","Le forme della discendenza","Il matrimonio","Il genere"]
def cover(cam=False,active=None,page=1,prog=1.0):
    im,d=new()
    im.paste(LOGO_B,(80*S,50*S),LOGO_B)
    d.line((80*S,124*S,1840*S,124*S),fill='#E3E7EE',width=S)
    txt(d,(80,160),'SCIENZE UMANE · VIDEOLEZIONE',font(FB,26),TEL,sp=3.5)
    f=font(BRI,78);words=TITOLO.split(' ');lines=[];cur=[]
    for w in words:
        if tw(' '.join(cur+[w]),f)>1260 and cur: lines.append(' '.join(cur));cur=[w]
        else: cur.append(w)
    lines.append(' '.join(cur));y=215
    for l in lines: txt(d,(80,y),l,f,BLU);y+=92
    rr(d,(80,y+8,165,y+13),3,fill=TEL);y+=62
    # box argomenti
    bx=(80,y,1000,y+80+len(ARGS)*68)
    shadow(im,bx,20,blur=16,off=8,alpha=45)
    rr(d,bx,20,fill='#F4F7FB',outline='#DCE3EF',width=2)
    txt(d,(112,y+26),'ARGOMENTI',font(FB,22),TEL,sp=3)
    yy=y+74
    for i,a in enumerate(ARGS):
        on=(active==i)
        if on:
            rr(d,(100,yy-6,980,yy+54),14,fill='white',outline=GIA,width=5)
            d.ellipse((120*S,(yy+18)*S,138*S,(yy+36)*S),fill=GIA,outline=BLU,width=2*S)
        else:
            d.ellipse((120*S,(yy+18)*S,138*S,(yy+36)*S),fill=TEL)
        txt(d,(160,yy+2),a,font(FB,38),BLU if (on or active is None) else '#5F6B86');yy+=68
    footer(d,page)
    if cam: camframe(im,d);band(im,d)
    return fin(im)
