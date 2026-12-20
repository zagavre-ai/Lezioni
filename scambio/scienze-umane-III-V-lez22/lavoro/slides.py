from gfx import *
from dati import *
LH=60; SZ=40; CW=1290; CX=90
def card_layout(c):
    lead,text,bul=c
    runs=[]
    if lead: runs.append((lead+' ','b'))
    if text: runs.append((text,'r'))
    lines=runs_wrap(runs,CW-52-30,SZ,LH) if runs else []
    bl=[]
    if bul:
        for b in bul: bl.append(runs_wrap([('• '+b,'r')],CW-52-30-26,SZ,LH))
    n=len(lines)+sum(len(x) for x in bl)
    return lines,bl,n*LH+44
def slide_geometry(sd):
    tl=wrap(sd['t'],F('t',54),CW)
    y=40+len(tl)*66+22
    out=[]
    for c in sd['cards']:
        lines,bl,h=card_layout(c); out.append((y,h,lines,bl)); y+=h+26
    assert y-26<=1010, (sd['t'],y)
    return tl,out
def render_slide(key,lit=None,page=1,cam=True,dim=True):
    sd=S[key]; im=Image.new('RGBA',(W,H),WHITE+(255,)); d=ImageDraw.Draw(im)
    tl,geo=slide_geometry(sd)
    for i,l in enumerate(tl): d.text((CX,36+i*66),l,font=F('t',54),fill=BLUE)
    for i,(y,h,lines,bl) in enumerate(geo):
        on=(lit==i) or not dim
        box=(CX,y,CX+CW,y+h)
        if on:
            shadow(im,box,22,18,(0,8),(90,100,120),60)
            d=ImageDraw.Draw(im)
            d.rounded_rectangle(box,22,fill=WHITE,outline=YEL if lit==i else (200,208,222),width=7 if lit==i else 3)
            col=NIGHT
            if lit==i:
                d.ellipse((CX+20,y+30,CX+20+20,y+30+20),fill=YEL,outline=NIGHT,width=3)
        else:
            d.rounded_rectangle(box,22,fill=(241,244,249),outline=(213,220,232),width=3); col=(62,74,106)
        ty=y+22; tx=CX+52
        draw_lines(d,lines,tx,ty,LH,col); ty+=len(lines)*LH
        for b in bl:
            draw_lines(d,b,tx+26,ty,LH,col); ty+=len(b)*LH
    if cam:
        shadow(im,(1428,148,1840,457),6,20,(0,10),(90,100,120),90); d=ImageDraw.Draw(im)
        d.rectangle((1428,148,1840,457),fill=(235,238,244))
        d.rectangle((1428,457,1840,537),fill=YEL)
        d.text((1634,474),DOCENTE_NOME,font=F('x',30),fill=NIGHT,anchor='ma')
        d.text((1634,508),DOCENTE_RUOLO,font=F('b',24),fill=NIGHT,anchor='ma')
    ky=585 if cam else 160
    d.text((1428,ky),"Parole chiave",font=F('b',30),fill=BLUE)
    for i,k in enumerate(sd['kw'][:5]):
        yy=ky+54+i*66
        d.rounded_rectangle((1428,yy,1840,yy+52),14,fill=(255,247,170),outline=(230,200,0),width=2)
        d.text((1448,yy+26),k,font=F('b',28),fill=NIGHT,anchor='lm')
    d.text((90,1034),f"{MATERIA} · Pagina {page}",font=F('b',26),fill=(70,84,120))
    return im.convert('RGB')
if __name__=='__main__':
    for k in S: slide_geometry(S[k])
    render_slide('intro',1,3).save('/home/user/w/t_intro.png'); render_slide('percorso2',0,3).save('/home/user/w/t_p2.png')
