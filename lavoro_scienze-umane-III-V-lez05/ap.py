from anim import *
from dark import sentences
NAVY=BLU
def base_ap(title):
    im,d=lib.new()
    im.paste(lib.LOGO_B,(80*S,50*S),lib.LOGO_B)
    d.line((80*S,124*S,1840*S,124*S),fill='#E3E7EE',width=S)
    txt(d,(80,148),'APPROFONDIMENTO',font(FB,25),TEL,sp=3.2)
    txt(d,(80,190),title,font(BRI,60),BLU)
    d.line((80*S,981*S,1840*S,981*S),fill='#E3E7EE',width=S)
    txt(d,(80,1001),'SCIENZE UMANE',font(FB,22),TEL,sp=3)
    return lib.fin(im).convert('RGB')
def tri(d,cx,cy,r=44,fill='white',out=NAVY,w=5):
    d.polygon([(cx*S,(cy-r)*S),((cx-r*1.05)*S,(cy+r*0.8)*S),((cx+r*1.05)*S,(cy+r*0.8)*S)],fill=fill,outline=out,width=w*S)
def circ(d,cx,cy,r=40,fill='white',out=NAVY,w=5):
    d.ellipse(((cx-r)*S,(cy-r)*S,(cx+r)*S,(cy+r)*S),fill=fill,outline=out,width=w*S)
def ln(d,p,q,col=NAVY,w=5,dash=False):
    if not dash: d.line((p[0]*S,p[1]*S,q[0]*S,q[1]*S),fill=col,width=w*S);return
    n=int(math.hypot(q[0]-p[0],q[1]-p[1])/22)
    for i in range(0,n,2):
        a=(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n);b=(p[0]+(q[0]-p[0])*(i+1)/n,p[1]+(q[1]-p[1])*(i+1)/n)
        d.line((a[0]*S,a[1]*S,b[0]*S,b[1]*S),fill=col,width=w*S)
def label(d,xy,s,f=None,col=NAVY,anchor='ma',bg=None):
    f=f or font(FB,36)
    if bg:
        w_=tw(s,f)+28;x,y=xy
        x0=x-w_/2 if anchor=='ma' else x
        rr(d,(x0,y-6,x0+w_,y+f.size/S*1.25+6),12,fill=bg)
        txt(d,(x0+14,y),s,f,col)
    else: txt(d,xy,s,f,col,anchor)
def card(d,box,title,body,col='#DCEEFB',bd='#1D4ED8',ft=40,fb=36):
    x0,y0,x1,y1=box;rr(d,box,20,fill=col,outline=bd,width=4)
    y=y0+20
    for l in lib.wrap([(title,True)],x1-x0-50,font(FB,ft),font(FB,ft)): 
        txt(d,(x0+26,y),' '.join(w for w,b in l),font(FB,ft),BLU);y+=ft*1.3
    y+=6
    for l in lib.wrap([(body,False)],x1-x0-50,font(FM,fb),font(FM,fb)):
        txt(d,(x0+26,y),' '.join(w for w,b in l),font(FM,fb),BLU);y+=fb*1.3
def caption(text):
    im,d=newlayer()
    rr(d,(80,826,1840,962),22,fill='#F4F7FB',outline='#DCE3EF',width=2)
    ls=lib.wrap([(text,False)],1700,font(FM,38),font(FM,38))
    y=826+68-len(ls)*26
    for l in ls: txt(d,(120,y),' '.join(w for w,b in l),font(FM,38),BLU);y+=52
    return down(im)
class Ap:
    def __init__(s,name,title,voice,jing=None):
        s.name=name;s.V=Voice(voice);s.base=base_ap(title);s.items=[];s.lead=0.5
        s.sent=sentences(s.V.text)
    def add(s,L,t_in,t_out=None,fade=0.45): s.items.append((L,s.lead+t_in,None if t_out is None else s.lead+t_out,fade))
    def scene(s,phrase,layers,until=None,stag=0.35):
        """layers [(RGBA...)] appaiono in sequenza dal cue 'phrase' fino al cue 'until'"""
        t0=s.V.t(phrase)-0.3;t1=s.V.t(until)-0.3 if until else None
        for i,L in enumerate(layers): s.add(L,t0+i*stag,t1)
    def build(s):
        V=s.V
        # didascalie
        for i,sn in enumerate(s.sent):
            t0=V.t(' '.join(sn.split()[:3]))-0.15
            t1=V.t(' '.join(s.sent[i+1].split()[:3]))-0.15 if i+1<len(s.sent) else V.dur+0.3
            s.add(caption(sn),t0,t1,0.25)
        D=s.lead+V.dur+0.9
        def fn(t):
            key=[];vis=[]
            for L,a,b,f in s.items:
                al=ease((t-a)/f)
                if b is not None: al=min(al,1-ease((t-b)/f))
                if al>0: vis.append((L,al));key.append((id(L),round(al*16)))
            def mk():
                im=s.base.convert('RGBA')
                for L,al in vis:
                    if al<1: L=L.copy();L.putalpha(L.getchannel('A').point(lambda v:int(v*al)))
                    im.alpha_composite(L)
                return im.convert('RGB')
            return tuple(key),mk
        r=render(s.name,D,fn);r['audio']=[(V.wav,s.lead,1.0)];r['voice']=V;return r
def L_(fn,dy=70):
    im,d=newlayer();fn(d,im);L=down(im)
    o=Image.new('RGBA',L.size,(0,0,0,0));o.paste(L,(0,dy));return o
