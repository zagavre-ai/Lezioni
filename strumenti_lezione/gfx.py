from PIL import Image,ImageDraw,ImageFont,ImageFilter
import re,os
W,H=1920,1080
NOTTE=(11,21,48);BLU=(32,96,175);GIALLO=(255,230,0);BIANCO=(255,255,255)
FD='/home/user/Lezioni/kit/caratteri/'
_c={}
def F(nome,sz):
    k=(nome,sz)
    if k not in _c:_c[k]=ImageFont.truetype(FD+{'titolo':'BricolageGrotesque-ExtraBold.ttf','reg':'Figtree-Medium.ttf','bold':'Figtree-Bold.ttf','xbold':'Figtree-ExtraBold.ttf','semi':'Figtree-SemiBold.ttf'}[nome],sz)
    return _c[k]
LOGO={n:Image.open(f'/tmp/claude-0/w/build/logo_{n}.png') for n in ('blu','bianco')}
def logo(im,x,y,w,kind='blu'):
    l=LOGO[kind];h=int(l.height*w/l.width);im.alpha_composite(l.resize((w,h),Image.LANCZOS),(x,y))
def tw(d,t,f):return d.textlength(t,font=f)
def rich_tokens(txt):
    out=[]
    for i,part in enumerate(re.split(r'\*\*',txt)):
        for w in re.findall(r'\S+|\n',part):out.append((w,i%2==1))
    return out
def wrap_rich(d,txt,sz,width,fonts=('reg','bold')):
    fr,fb=F(fonts[0],sz),F(fonts[1],sz);lines=[[]];cur=0;sp=tw(d,' ',fr)
    for w,b in rich_tokens(txt):
        if w=='\n':lines.append([]);cur=0;continue
        f=fb if b else fr;ww=tw(d,w,f)
        if lines[-1] and cur+sp+ww>width:lines.append([]);cur=0
        if lines[-1]:cur+=sp
        lines[-1].append((w,b,f));cur+=ww
    return lines
def draw_rich(d,x,y,lines,lh,fill):
    sp=d.textlength(' ',font=lines[0][0][2]) if lines and lines[0] else 10
    for ln in lines:
        cx=x
        for w,b,f in ln:
            d.text((cx,y),w,font=f,fill=fill);cx+=d.textlength(w,font=f)+sp
        y+=lh
    return y
def shadow(im,box,r=22,blur=26,off=(0,10),alpha=70,col=(60,70,90)):
    sh=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(sh)
    x0,y0,x1,y1=box;d.rounded_rectangle((x0+off[0],y0+off[1],x1+off[0],y1+off[1]),r,fill=col+(alpha,))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
# ---------- slide ----------
CX,CW=72,1290
def card_layout(cards,sz=40,y0=330):
    d=ImageDraw.Draw(Image.new('RGBA',(10,10)));res=[];y=y0
    for c in cards:
        lines=wrap_rich(d,c['t'],sz,CW-84);h=len(lines)*58+56
        nota=c.get('nota');nl=[]
        if nota:nl=wrap_rich(d,nota,30,CW-84);h+=len(nl)*42+8
        res.append((y,h,lines,nl));y+=h+34
    return res
def draw_card(im,i,lay,c,lit):
    y,h,lines,nl=lay[i];d=ImageDraw.Draw(im)
    shadow(im,(CX,y,CX+CW,y+h),r=24,blur=22,off=(0,8),alpha=55 if lit else 40)
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((CX,y,CX+CW,y+h),24,fill=(255,255,255) if lit else (246,248,252),outline=GIALLO if lit else (214,221,233),width=7 if lit else 2)
    col=NOTTE if lit else (92,104,130)
    if lit:d.ellipse((CX+26,y+34,CX+50,y+58),fill=GIALLO,outline=NOTTE,width=2)
    ty=draw_rich(d,CX+66,y+28,lines,58,col)
    if nl:draw_rich(d,CX+66,ty+4,nl,42,BLU if lit else (110,124,150))
def slide_base(titolo,cards,pagina,chiavi,materia='PSICOLOGIA',kicker=None,cam=True,lit=None):
    im=Image.new('RGBA',(W,H),(255,255,255,255));d=ImageDraw.Draw(im)
    logo(im,64,36,210)
    d.text((CX,138),(kicker or materia+' · VIDEOLEZIONE'),font=F('bold',26),fill=BLU)
    lt=wrap_rich(d,titolo,72,CW,('titolo','titolo'));ty=178
    for ln in lt:
        d.text((CX,ty),' '.join(w for w,_,_ in ln),font=F('titolo',72),fill=NOTTE);ty+=84
    d.rectangle((CX,ty+4,CX+110,ty+10),fill=NOTTE)
    lay=card_layout(cards,y0=max(330,ty+44))
    for i,c in enumerate(cards):draw_card(im,i,lay,c,lit==i)
    if cam:
        shadow(im,(1428,148,1840,457),r=6,blur=24,off=(0,14),alpha=90,col=(70,76,92))
        d=ImageDraw.Draw(im);d.rectangle((1428,148,1840,457),fill=(235,238,244))
        ban=Image.new('RGBA',(470,130),(0,0,0,0));bd=ImageDraw.Draw(ban)
        bd.rounded_rectangle((15,15,455,100),8,fill=GIALLO)
        bd.text((34,24),'Giorgio Mazzotti',font=F('titolo',34),fill=NOTTE);bd.text((34,67),'PROF. DI PSICOLOGIA',font=F('xbold',20),fill=NOTTE)
        ban=ban.rotate(1.8,resample=Image.BICUBIC,expand=False)
        sh=Image.new('RGBA',im.size,(0,0,0,0));sh.paste(ban,(1413,432));shb=sh.filter(ImageFilter.GaussianBlur(10))
        a=shb.getchannel('A').point(lambda v:int(v*0.35));gs=Image.new('RGBA',im.size,(60,66,84,0));gs.putalpha(a);im.alpha_composite(gs,(0,8))
        im.alpha_composite(sh)
        d=ImageDraw.Draw(im)
        if chiavi:
            d.text((1428,640),'PAROLE CHIAVE',font=F('xbold',24),fill=BLU);yy=684
            for k in chiavi[:5]:
                tw_=tw(d,k,F('semi',32))+44
                d.rounded_rectangle((1428,yy,1428+tw_,yy+52),14,fill=(240,244,251),outline=(200,212,232),width=2)
                d.text((1450,yy+8),k,font=F('semi',32),fill=NOTTE);yy+=64
    d=ImageDraw.Draw(im)
    d.line((CX,1018,1848,1018),fill=(226,231,240),width=2)
    d.text((CX,1034),materia,font=F('xbold',22),fill=BLU)
    t='Pagina %d'%pagina;d.text((1848-tw(d,t,F('xbold',22)),1034),t,font=F('xbold',22),fill=BLU)
    return im.convert('RGB'),lay
def card_layer(titolo,cards,i,lay):
    # livello trasparente: solo la card accesa (a tutto schermo)
    im=Image.new('RGBA',(W,H),(0,0,0,0));draw_card(im,i,lay,cards[i],True);return im
# ---------- livelli su blu ----------
def blue_text_layer(builder):
    im=Image.new('RGBA',(W,H),(0,0,0,0));builder(im,ImageDraw.Draw(im));return im
