from common import *
MATERIA='Scienze umane'
TITOLO='Lo sguardo antropologico sul sacro'
PEACH=((255,224,204),(232,131,58)); SKY=((204,232,255),(46,139,224)); STRAW=((255,244,176),(201,168,0))
MINT=((200,243,222),(47,174,107)); LILAC=((226,214,255),(138,92,214))
def rich_layout(d,text,maxw,fs):
    fb=font('x',fs); fr=font('m',fs)
    lead,rest='',text
    if ': ' in text[:70]: lead,rest=text.split(': ',1); lead+=': '
    toks=[(w,fb) for w in lead.split(' ') if w]+[(w,fr) for w in rest.split(' ') if w]
    lines=[[]];x=0;sp=tw(d,' ',fr)
    for w,f in toks:
        ww=tw(d,w,f)
        if x+ww>maxw and lines[-1]: lines.append([]);x=0
        lines[-1].append((x,w,f)); x+=ww+sp
    return lines
def draw_lines(d,lines,x,y,lh,fill):
    for i,l in enumerate(lines):
        for dx,w,f in l: d.text((x+dx,y+i*lh),w,font=f,fill=fill)
def footer(im,page,dark=False):
    d=ImageDraw.Draw(im); f=font('b',24)
    d.text((100,H-58),f'{MATERIA}  ·  Pagina {page}',font=f,fill=(190,200,225) if dark else (95,105,130))
def camcol(im,keywords,show):
    if not show: return
    shadow(im,(1428,148,1428+412,148+309),r=6,blur=16,off=(0,10),alpha=95)
    d=ImageDraw.Draw(im)
    d.rectangle((1428,457,1428+412,457+90),fill=YEL)
    ctext(d,1428+206,468,'Giorgio Mazzotti',font('x',32),NAVY); ctext(d,1428+206,508,'Prof. di Scienze umane',font('b',26),NAVY)
    if keywords:
        d.text((1428,590),'Parole chiave',font=font('x',32),fill=BLUE)
        y=642
        for k in keywords[:5]:
            f=font('b',30); w=min(tw(d,k,f)+40,412)
            d.rounded_rectangle((1428,y,1428+w,y+52),14,fill=(232,240,252),outline=(190,208,236),width=2)
            d.text((1428+20,y+7),k,font=f,fill=NAVY); y+=66
def card_boxes(d,cards,fs=40,x0=100,w=1240,y0=190,gap=34):
    out=[];y=y0
    for t in cards:
        lines=rich_layout(d,t,w-90,fs); h=len(lines)*(fs+14)+46
        out.append((y,h,lines)); y+=h+gap
    return out,y
def slide_frame(title,cards,active,keywords,page,cam,fs=40):
    im=white(); d=ImageDraw.Draw(im)
    tf=font('t',66); tl=wrap(d,title,tf,1200)
    for i,l in enumerate(tl): d.text((100,50+i*76),l,font=tf,fill=BLUE)
    y0=50+len(tl)*76+50
    boxes,yend=card_boxes(d,cards,fs,y0=y0)
    assert yend<H-90,('slide troppo alta',title,yend)
    for i,(y,h,lines) in enumerate(boxes):
        act=(i==active)
        shadow(im,(100,y,1340,y+h),r=20,blur=12,off=(0,7),alpha=55 if act else 30)
        d=ImageDraw.Draw(im)
        d.rounded_rectangle((100,y,1340,y+h),20,fill=WHITE if act else (247,248,251),outline=YEL if act else (214,219,230),width=7 if act else 2)
        if act: d.ellipse((124,y+20,146,y+42),fill=YEL,outline=(190,170,0),width=2)
        draw_lines(d,lines,150 if True else 120,y+23,fs+14,NAVY if act else (112,120,142))
    footer(im,page); camcol(im,keywords,cam)
    return im
def blue_canvas():
    return rgba()
def title_card(sub,title,small=None,t=1.0):
    im=rgba(); d=ImageDraw.Draw(im)
    if small:
        ctext(d,W/2,300,small,font('b',44),(255,230,0))
    f=font('t',104); ls=wrap(d,title,f,1500); y=420-(len(ls)-1)*55
    for l in ls: ctext(d,W/2,y,l,f,WHITE); y+=120
    if sub: ctext(d,W/2,y+30,sub,font('m',48),(200,215,245))
    return im
def lines_card(title,lines,lit,fs=46,dark=True,ytop=230,tag=None,w=1500,x0=210):
    """scheda blu: righe che si accendono"""
    im=rgba(); d=ImageDraw.Draw(im)
    if tag: d.text((x0,90),tag.upper(),font=font('x',34),fill=YEL)
    d.text((x0,140),title,font=font('t',54),fill=WHITE)
    y=ytop; ff=font('m',fs); fb=font('x',fs)
    for i,t in enumerate(lines):
        ls=wrap(d,t,ff,w-110); h=len(ls)*(fs+12)+30
        act=(i==lit); done=(i<lit)
        if act: d.rounded_rectangle((x0-20,y-8,x0+w,y+h-8),18,fill=(255,255,255,255),outline=YEL,width=7)
        else: d.rounded_rectangle((x0-20,y-8,x0+w,y+h-8),18,fill=(255,255,255,40),outline=(255,255,255,90),width=2)
        if act: d.ellipse((x0,y+14,x0+22,y+36),fill=YEL)
        col=NAVY if act else (225,232,250)
        for j,l in enumerate(ls): d.text((x0+44,y+4+j*(fs+12)),l,font=ff,fill=col)
        y+=h+14
    assert y<H-30,('righe troppo alte',title,y)
    return im
# ---------- mappe
class MapSpec:
    def __init__(s,title,nodes): s.title=title; s.nodes=nodes
def draw_map(spec,shown,active,page=None,full=False):
    """nodes: dict(id,text,cx,y,w,color,parent,label,anchor). shown: set ids; active: id o None"""
    im=white(); d=ImageDraw.Draw(im)
    tf=font('t',58); tl=wrap(d,spec.title,tf,1300)
    for i,l in enumerate(tl): d.text((90,48+i*66),l,font=tf,fill=BLUE)
    # legenda
    lg=[('Concetto centrale',PEACH),('Date e sequenze',SKY),('Parole chiave',STRAW),('Esempi e opere',MINT),('Conseguenze',LILAC)]
    f=font('b',26); lx=1490; ly=40
    d.rounded_rectangle((lx-20,ly-14,W-30,ly+5*40+8),14,fill=WHITE,outline=(205,210,225),width=2)
    for i,(n,c) in enumerate(lg):
        d.rounded_rectangle((lx,ly+i*40+4,lx+36,ly+i*40+30),6,fill=c[0],outline=c[1],width=3); d.text((lx+52,ly+i*40),n,font=f,fill=NAVY)
    fs=36; fbold=font('x',fs); freg=font('m',fs)
    nodes={n['id']:n for n in spec.nodes}
    geo={}
    for n in spec.nodes:
        lines=[]
        for t in n['text']: lines+=wrap(d,t,fbold if n.get('bold',True) else freg,n['w']-50)
        h=len(lines)*(fs+10)+36; geo[n['id']]=(n['cx']-n['w']//2,n['y'],n['w'],h,lines)
    # frecce prima
    for n in spec.nodes:
        if n['id'] not in shown or not n.get('parent'): continue
        px,py,pw,ph,_=geo[n['parent']]; x,y,w,h,_=geo[n['id']]
        a=(px+pw//2,py+ph); b=(x+w//2,y)
        my=(a[1]+b[1])//2
        pts=[a,(a[0],my),(b[0],my),b]
        if n.get('pstart'): a=n['pstart']; pts=[a,(a[0],my),(b[0],my),b]
        d.line(pts,fill=NAVY,width=4,joint='curve')
        # punta
        d.polygon([(b[0],b[1]),(b[0]-11,b[1]-20),(b[0]+11,b[1]-20)],fill=NAVY)
        if n.get('label'):
            lf=font('m',34); ls=n['label'].split('\n'); lw=max(tw(d,l,lf) for l in ls); lh=len(ls)*42
            cy=(my+b[1]-20)//2+8; lx2=b[0]
            d.rectangle((lx2-lw/2-12,cy-lh/2-2,lx2+lw/2+12,cy+lh/2+2),fill=WHITE)
            for i,l in enumerate(ls): ctext(d,lx2,cy-lh/2+i*42,l,lf,NAVY)
    for n in spec.nodes:
        if n['id'] not in shown: continue
        x,y,w,h,lines=geo[n['id']]; col=n['color']; act=(n['id']==active)
        shadow(im,(x,y,x+w,y+h),r=16,blur=8,off=(0,5),alpha=50); d=ImageDraw.Draw(im)
        d.rounded_rectangle((x,y,x+w,y+h),16,fill=YEL if act else col[0],outline=col[1],width=6)
        for i,l in enumerate(lines):
            ff=fbold if n.get('bold',True) else freg
            if n.get('align')=='left': d.text((x+26,y+18+i*(fs+10)),l,font=ff,fill=NAVY)
            else: ctext(d,x+w/2,y+18+i*(fs+10),l,ff,NAVY)
    if page: footer(im,page)
    return im
