from gfx import *
CAM=(1428,148,412,309)
MAT='PSICOLOGIA'
def base(kicker,title,page,logo=True):
    im=Image.new('RGBA',(1920,1080),(255,255,255,255)); d=ImageDraw.Draw(im)
    lg=LOGO.resize((172,int(172*LOGO.height/LOGO.width)),Image.LANCZOS); im.alpha_composite(lg,(80,48))
    d.line((80,124,1840,124),fill=(226,232,240),width=2)
    d.line((80,981,1840,981),fill=(226,232,240),width=2)
    spaced(d,(80,1000),MAT,font(FIGB,22),BLUE,4)
    pg=f'Pagina {page}'; spaced(d,(1840-spaced_w(pg,font(FIGB,22),4),1000),pg,font(FIGB,22),BLUE,4)
    spaced(d,(80,148),kicker.upper(),font(FIGB,24),BLUE,4)
    return im,d
def right_column(im,d,keywords):
    x,y,w,h=CAM
    shadow(im,(x,y,x+w,y+h),16,24,(0,12),70)
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((x,y,x+w,y+h),16,fill=(30,41,59))   # segnaposto sotto il video
    # fascia gialla leggermente inclinata
    band=Image.new('RGBA',(w+30,130),(0,0,0,0));bd=ImageDraw.Draw(band)
    bd.rectangle((8,10,w+20,110),fill=YEL)
    bd.text((34,20),'Giorgio Mazzotti',font=font(BRI,36),fill=NAVY)
    bd.text((34,68),'PROF. DI PSICOLOGIA',font=font(FIGB,22),fill=NAVY)
    band=band.rotate(2,resample=Image.BICUBIC,expand=False)
    shadow(im,(x,y+h+14,x+w,y+h+104),4,12,(0,6),50)
    im.alpha_composite(band,(x-12,y+h+4))
    d=ImageDraw.Draw(im)
    if keywords:
        ky=y+h+150
        spaced(d,(x,ky),'PAROLE CHIAVE',font(FIGB,22),BLUE,4)
        yy=ky+44
        for k in keywords[:5]:
            d.ellipse((x,yy+13,x+12,yy+25),fill=BLUE)
            d.text((x+28,yy),k,font=font(FIGS,30),fill=NAVY); yy+=46
    return d
def draw_card(im,box,text,active,fs=40):
    x0,y0,x1,y1=box
    if active:
        shadow(im,box,18,18,(0,8),70)
        d=ImageDraw.Draw(im); d.rounded_rectangle(box,18,fill=(255,255,255),outline=YEL,width=6)
        d.ellipse((x0+26,y0+28,x0+44,y0+46),fill=YEL,outline=(200,170,0),width=2)
        col=NAVY
    else:
        d=ImageDraw.Draw(im); d.rounded_rectangle(box,18,fill=(248,250,252),outline=(226,232,240),width=2)
        col=(71,85,105)
    rich(d,(x0+66,y0+22),text,font(FIGR,fs),font(FIGB,fs),col,(x1-x0)-66-30,60)
def layout(cards,maxh=640,maxn=3,fs=40,w=1305-96):
    """divide le card in pagine: max 3 card, che stiano in altezza"""
    pages=[];cur=[];h=0
    for i,t in enumerate(cards):
        ch=card_height(t,w,fs)
        if cur and (len(cur)>=maxn or h+ch+16>maxh):
            pages.append(cur);cur=[];h=0
        cur.append(i);h+=ch+16
    if cur: pages.append(cur)
    return pages
def slide_png(kicker,title,cards,idx,active,page,keywords,fs=40):
    """idx: indici delle card mostrate; active: indice della card accesa (o None)"""
    im,d=base(kicker,title,page)
    tf=font(BRI,64); lines=wrap(d,title,tf,1250)
    for k,l in enumerate(lines): d.text((80,196+k*74),l,font=tf,fill=NAVY)
    ty=196+len(lines)*74
    d.rounded_rectangle((80,ty+8,164,ty+14),3,fill=BLUE)
    y=ty+44
    for i in idx:
        h=card_height(cards[i],1305-96,fs)
        draw_card(im,(80,y,1385,y+h),cards[i],i==active,fs); y+=h+16
    right_column(im,ImageDraw.Draw(im),keywords)
    return im.convert('RGB')
