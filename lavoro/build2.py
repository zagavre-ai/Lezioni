# -*- coding: utf-8 -*-
from build import *
SND='/home/user/Lezioni/kit/suoni/'
def hexc(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))
def snd(n): return SND+n+'.wav'
HEAD_OFF=0.95
def head_audio(head,t_voice=None):
    if head=='trans': return [(snd('trans'),0.0,0.8,0)],HEAD_OFF
    if head in ('titolo','repaso','quiz','finale'): return [(snd(head),0.5,0.9,0)],0.5+dur(snd(head))-0.6
    return [],0.0
def tail_audio(D,tail):
    return [(snd('trans'),D-1.5,0.8,0)] if tail else []
def cover_png(cam):
    im,_=base_white('Psicologia · Videolezione',None,1)
    d=ImageDraw.Draw(im)
    f=F('bri',118); lines=wrap(d,spec.TITOLO,f,1280); y=250
    for l in lines: d.text((80,y),l,font=f,fill=BLUE); y+=128
    d.rounded_rectangle((80,y+14,200,y+22),4,fill=BLUE); 
    if cam: im.alpha_composite(cam_frame())
    return im
def cover_args_layer():
    im=new('t'); d=ImageDraw.Draw(im); y0=560
    shadow(im,(80,y0,1385,y0+380),24,22,(0,8),50); d=ImageDraw.Draw(im)
    d.rounded_rectangle((80,y0,1385,y0+380),24,fill=(248,250,253,255),outline=(222,229,240),width=2)
    spaced(d,(116,y0+26),'ARGOMENTI',F('bold',24),BLUE,4)
    for i,a in enumerate(spec.ARGS):
        yy=y0+80+i*72
        d.ellipse((120,yy+10,142,yy+32),fill=BLUE); d.text((164,yy-2),a,font=F('semi',36),fill=NAVY)
    return im
def build_cover(page=1):
    """copertina animata con voce di benvenuto (senza riquadro del prof)"""
    wav,d,real=voice('INTRO_BENV'); v=prep_voice('INTRO_BENV')
    D=HEAD_OFF+d+1.2
    base=cover_png(False); bp=WD+'png/cover_nocam.png'; base.save(bp)
    args=cover_args_layer(); ap=WD+'png/cover_args.png'; args.save(ap)
    # il titolo esce con la voce: base senza titolo
    b2,_=base_white('Psicologia · Videolezione',None,1); b2p=WD+'png/cover_empty.png'; b2.save(b2p)
    tit=new('t'); dd=ImageDraw.Draw(tit); f=F('bri',118); y=250
    for l in wrap(dd,spec.TITOLO,f,1280): dd.text((80,y),l,font=f,fill=BLUE); y+=128
    dd.rounded_rectangle((80,y+14,200,y+22),4,fill=BLUE); tp=WD+'png/cover_title.png'; tit.save(tp)
    out=WD+'clips/c_cover.mkv'
    a,off=head_audio('trans')
    scene(out,D,'white',[(b2p,0,None,0),(tp,0.5,None,0.6),(ap,1.8,None,0.6)],audio=a+[(v,HEAD_OFF,1.0,30)],fade_in=0.4,fade_out=0.2)
    return out,D
def build_arg_slide(page=2):
    units=["In questa lezione vediamo quattro argomenti.","Primo: che cos'è il lavoro e quali tipi di lavoro esistono.","Secondo: la rivoluzione industriale e la divisione del lavoro.","Terzo: i modelli di organizzazione della produzione, da Taylor a Toyota.","Quarto: il lavoro oggi, tra società postindustriale, Industria cinque punto zero ed economia circolare."]
    ts,d=unit_times('ARGOMENTI',units); v=prep_voice('ARGOMENTI'); D=HEAD_OFF+d+1.5
    im,y=base_white('Videolezione','Di cosa parliamo',page,tsize=72); bp=WD+'png/arg_base.png'
    ys=[];yy=300
    for i,a in enumerate(spec.ARGS):
        ys.append(yy); h=draw_card(im,80,yy,'%d  ·  %s'%(i+1,a),'dim',fs=44,w=1500,lead_bold=False); yy+=h+34
    im.save(bp); ov=[]
    for i in range(4):
        lay=new('t'); draw_card(lay,80,ys[i],'%d  ·  %s'%(i+1,spec.ARGS[i]),'lit',fs=44,w=1500,lead_bold=False); p=WD+'png/arg_l%d.png'%i; lay.save(p)
        t0=HEAD_OFF+ts[i+1]; t1=HEAD_OFF+(ts[i+2] if i<3 else d+1.0)
        ov.append((p,t0,t1,0.25))
    a,_=head_audio('trans'); out=WD+'clips/c_args.mkv'
    scene(out,D,'white',[(bp,0,None,0)]+ov,audio=a+[(v,HEAD_OFF,1.0,30)],fade_in=0.4,fade_out=0.3)
    return out,D
