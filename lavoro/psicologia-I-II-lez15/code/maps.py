from dark import *
from gfx import _d
# classi BES: fondo, bordo
CL={'c':((255,220,198),(194,65,12)),'d':((220,238,251),(29,78,216)),'k':((255,243,191),(161,98,7)),'m':((221,243,228),(21,128,61)),'l':((235,227,247),(109,40,217))}
LEG=[('c','concetto centrale'),('d','date e sequenze'),('k','parole chiave'),('m','esempi e opere'),('l','conseguenze')]
FS=34; LH=44
def nlines(text,w,fnt=None):
    fnt=fnt or font(FIGS,FS); return wrap(_d,text,fnt,w-40)
class MN:
    def __init__(s,id,text,cls,cx,top,w,fs=FS,upper=False):
        s.id,s.cls,s.cx,s.top,s.w=id,cls,cx,top,w; s.fs=fs
        s.text=text.upper() if upper else text
        fnt=font(BRI if cls=='c' else FIGS,fs); s.fnt=fnt
        s.lines=[]
        for para in s.text.split('\n'): s.lines+=wrap(_d,para,fnt,w-36)
        s.lh=int(fs*1.3); s.h=len(s.lines)*s.lh+34
    @property
    def x(s): return s.cx-s.w//2
    @property
    def bottom(s): return s.top+s.h
    def img(s,hl=False):
        fill,line=CL[s.cls]; pad=16
        im=Image.new('RGBA',(s.w+2*pad,s.h+2*pad),(0,0,0,0));d=ImageDraw.Draw(im)
        if hl: d.rounded_rectangle((0,0,s.w+2*pad-1,s.h+2*pad-1),22,fill=YEL)
        d.rounded_rectangle((pad,pad,pad+s.w,pad+s.h),16,fill=fill,outline=line,width=5)
        for i,l in enumerate(s.lines):
            tw=_d.textlength(l,font=s.fnt); d.text((pad+(s.w-tw)/2,pad+17+i*s.lh),l,font=s.fnt,fill=NAVY)
        return im
class Mappa:
    def __init__(s,titolo,nodes,edges,page=1,kicker='MAPPA'):
        s.titolo,s.nodes,s.edges,s.page,s.kicker=titolo,{n.id:n for n in nodes},edges,page,kicker
    def groups(s):
        g={}
        for e in s.edges:
            lab=e[2] if len(e)>2 else ''
            a=s.nodes[e[0]];b=s.nodes[e[1]]
            if lab and a.cx!=b.cx: g.setdefault((e[0],lab),[]).append(e)
        return g
    def edge_img(s,e):
        a=s.nodes[e[0]];b=s.nodes[e[1]];lab=e[2] if len(e)>2 else ''
        im=Image.new('RGBA',(1920,1080),(0,0,0,0));d=ImageDraw.Draw(im)
        ya=a.bottom+2; yb=b.top-4; mid=ya+44
        col=NAVY; wd=5
        pts=[(a.cx,ya),(a.cx,mid),(b.cx,mid),(b.cx,yb-26)] if a.cx!=b.cx else [(a.cx,ya),(b.cx,yb-26)]
        d.line(pts,fill=col,width=wd,joint='curve')
        d.polygon([(b.cx-14,yb-30),(b.cx+14,yb-30),(b.cx,yb)],fill=col)
        if lab:
            lf=font(FIGR,FS); tw=_d.textlength(lab,font=lf)
            g=s.groups().get((e[0],lab),[])
            if a.cx==b.cx: ly=(ya+yb)/2-LH/2; lx=b.cx
            elif len(g)>1:
                if g[0] is not e: lab=''
                lx=sum(s.nodes[x[1]].cx for x in g)/len(g); ly=mid-LH/2
            else: ly=(mid+yb-26)/2-LH/2+4; lx=b.cx
            if lab:
                d.rectangle((lx-tw/2-10,ly+2,lx+tw/2+10,ly+LH-4),fill=(255,255,255,255))
                d.text((lx-tw/2,ly),lab,font=lf,fill=NAVY)
        return im
    def header(s):
        im=Image.new('RGBA',(1920,1080),(255,255,255,255));d=ImageDraw.Draw(im)
        spaced(d,(80,30),s.kicker,font(FIGB,22),BLUE,4)
        x=1840
        for c,l in reversed(LEG):
            f=font(FIGS,20); w=_d.textlength(l,font=f); x-=w; d.text((x,30),l,font=f,fill=NAVY); x-=34
            fill,line=CL[c]; d.rounded_rectangle((x,31,x+26,53),5,fill=fill,outline=line,width=3); x-=22
        d.line((80,70,1840,70),fill=(203,213,225),width=2)
        tf=font(BRI,44); d.text((80,86),s.titolo,font=tf,fill=BLUE)
        d.line((80,981,1840,981),fill=(226,232,240),width=2)
        spaced(d,(80,1000),'PSICOLOGIA',font(FIGB,22),BLUE,4)
        pg=f'Pagina {s.page}'; spaced(d,(1840-spaced_w(pg,font(FIGB,22),4),1000),pg,font(FIGB,22),BLUE,4)
        return im
    def full(s):
        im=s.header()
        for e in s.edges: im.alpha_composite(s.edge_img(e))
        for n in s.nodes.values(): im.alpha_composite(n.img(),(n.x-16,n.top-16))
        return im
    def check(s):
        return max(n.bottom for n in s.nodes.values())
def row(nodes_spec,top,cls_default='k'): pass
def M(titolo,specs,edges,page=1):
    return Mappa(titolo,[MN(*sp[:4],*sp[4:]) if False else sp for sp in specs],edges,page)
