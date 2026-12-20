from anim import *
SUO='/home/user/Lezioni/kit/suoni/'
def sentences(text):
    return [x.strip() for x in re.split(r'(?<=[.!?])\s+',text) if x.strip()]
def dtext(d,xy,s,f,fill='white',anchor='la',sp=0): txt(d,xy,s,f,fill,anchor,sp)
def logo_layer(im):
    im.paste(lib.lgw(165),(80*S,50*S),lib.lgw(165))
def wrap_lines(s,f,maxw): 
    l=wrap([(s,False)],maxw,f,f);return [' '.join(w for w,b in ln) for ln in l]
def compose(base,layers,t):
    """layers: [(RGBA 1x, t_in, dur)]"""
    im=base.convert('RGBA')
    for L,ti,du in layers:
        a=ease((t-ti)/du)
        if a<=0: continue
        if a<1:
            L=L.copy();L.putalpha(L.getchannel('A').point(lambda v:int(v*a)))
        im.alpha_composite(L)
    return im.convert('RGB')
def keyl(t,layers): return tuple(round(ease((t-ti)/du)*24) for L,ti,du in layers)
def titolo(n,title):
    """scheda titolo argomento, 4.6 s, jingle titolo.wav a 0.3"""
    la,d=newlayer();logo_layer(la)
    dtext(d,(160,380),'ARGOMENTO %d'%n,font(FB,34),'#F5C84B',sp=8)
    lines=wrap_lines(title,font(BRI,120),1500);y=450
    ls=[]
    for ln in lines:
        l2,d2=newlayer();dtext(d2,(160,y),ln,font(BRI,120),'white');ls.append(down(l2));y+=140
    l3,d3=newlayer();rr(d3,(160,y+14,560,y+24),5,fill=GIA)
    L0=down(la);L3=down(l3)
    layers=[(L0,0.1,0.5)]+[(L,0.5+0.25*i,0.5) for i,L in enumerate(ls)]+[(L3,0.9+0.25*len(ls),0.6)]
    D=4.6
    def fn(t): return keyl(t,layers)+(int(t*30) if True else 0,),(lambda:compose(bgframe(t),layers,t))
    r=render('TIT%d'%n,D,fn);r['audio']=[(SUO+'titolo.wav',0.3,1.0)];return r
def scheda(name,kicker,title,sub,jingle,D,jt=0.5):
    la,d=newlayer();logo_layer(la)
    dtext(d,(160,360),kicker,font(FB,30),'#F5C84B',sp=7)
    ys=430
    for ln in wrap_lines(title,font(BRI,110),1400):
        dtext(d,(160,ys),ln,font(BRI,110),'white');ys+=128
    if sub:
        for ln in wrap_lines(sub,font(FM,42),1400): dtext(d,(160,ys+20),ln,font(FM,42),'#9FC3FF');ys+=58
    L=down(la);layers=[(L,0.15,0.6)]
    def fn(t): return keyl(t,layers)+(int(t*30),),(lambda:compose(bgframe(t),layers,t))
    r=render(name,D,fn);r['audio']=[(SUO+jingle,jt,1.0)];return r
def pillola(argn,argtitle,voice,kicker='RIPASSO',title='RIPASSO',sub=None):
    V=Voice(voice);S_=sentences(V.text)
    la,d=newlayer();logo_layer(la)
    dtext(d,(100,150),kicker,font(FB,28),'#F5C84B',sp=7)
    dtext(d,(100,196),title,font(BRI,96),'white')
    dtext(d,(100,310),argtitle,font(BRI,52),'#7FB6FF')
    L0=down(la)
    f=font(FM,36);fb=font(FB,36);pills=[];off=[];hls=[]
    y=380;lw=1720
    cues=[V.t(' '.join(s.split()[:3])) for s in S_]
    for i,s in enumerate(S_):
        lines=wrap_lines(s,f,lw-90);h=len(lines)*46+28
        for hl in (0,1):
            im,dd=newlayer()
            if hl:
                rr(dd,(100,y,100+lw,y+h),20,fill=(255,255,255,40),outline=GIA,width=6)
                dd.ellipse((124*S,(y+h/2-11)*S,146*S,(y+h/2+11)*S),fill=GIA)
            else:
                rr(dd,(100,y,100+lw,y+h),20,fill=(255,255,255,16),outline=(255,255,255,50),width=2)
            for k,ln in enumerate(lines): dtext(dd,(170,y+14+k*46),ln,f,'white' if hl else '#C9D6EE')
            (hls if hl else off).append(down(im))
        y+=h+12
    assert y<1030,y
    lead=2.2;D=lead+V.dur+1.0
    t_in=[lead+c-0.1 for c in cues];t_out=t_in[1:]+[lead+V.dur+0.4]
    def fn(t):
        act=[i for i in range(len(S_)) if t_in[i]<=t<t_out[i]];key=[]
        for i in range(len(S_)): key.append(round(ease((t-(0.9+0.15*i))/0.4)*12))
        key.append(tuple(act))
        def mk():
            im=bgframe(t).convert('RGBA');im.alpha_composite(L0)
            for i in range(len(S_)):
                a=ease((t-(0.9+0.15*i))/0.4)
                if a<=0: continue
                L=hls[i] if i in act else off[i]
                if a<1: L=L.copy();L.putalpha(L.getchannel('A').point(lambda v:int(v*a)))
                im.alpha_composite(L)
            return im.convert('RGB')
        return tuple(key)+(int(t*10),),mk
    r=render('PIL%d'%argn if isinstance(argn,int) else argn,D,fn)
    r['audio']=[(SUO+'repaso.wav',0.2,1.0),(V.wav,lead,1.0)];r['voice']=V;return r
