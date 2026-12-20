# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw
import lib, core, contenuto as c, voices
from lib import font, BR, FB, FR, GIALLO, NOTTE, BLU, text, wrap_rich, draw_lines, W, H
S=lib.K+'suoni/'
TRS=core.PX+'trans_s.wav'
if not os.path.exists(TRS):
    core.sh(['ffmpeg','-v','error','-y','-i',S+'trans.wav','-t','0.9','-af','afade=t=out:st=0.55:d=0.35',TRS])
WH=(255,255,255,255)
def layer(): return Image.new('RGBA',(W,H),(0,0,0,0))
def head(img,etichetta,sub=None):
    d=ImageDraw.Draw(img)
    img.alpha_composite(lib.logo_white(),(80,46)) if hasattr(lib,'logo_white') else None
    text(d,(110,96),'SCIENZE UMANE  ·  VIDEOLEZIONE',font(FB,26),(150,185,235,255),track=5,anchor='lm')
    text(d,(110,150),etichetta.upper(),font(FB,30),GIALLO+(255,),track=5,anchor='lm')
def card(img,box,lines,size,lit,alpha=1.0,dx=0,lh=None,center=False,pad=17):
    d=ImageDraw.Draw(img,'RGBA'); x0,y0,x1,y1=box; x0+=dx; x1+=dx
    a=int(255*alpha)
    if lit: d.rounded_rectangle((x0,y0,x1,y1),20,fill=(255,255,255,int(46*alpha)),outline=(255,230,0,a),width=6)
    else: d.rounded_rectangle((x0,y0,x1,y1),20,fill=(255,255,255,int(26*alpha)),outline=(255,255,255,int(60*alpha)),width=2)
    col=(255,255,255,a) if lit else (255,255,255,int(150*alpha))
    lh=lh or int(size*1.3)
    ty=y0+pad+(0 if len(lines)>1 else 0)
    for ln in lines:
        cx=x0+34+(26 if lit else 0)*0
        for w,fn in ln:
            f=font(fn,size)
            wcol=col
            d.text((cx,ty),w,font=f,fill=wcol); cx+=f.getlength(w)+f.getlength(' ')
        ty+=lh
def blocks(items,size,maxw,fn=FB,pre=None):
    out=[]
    for it in items:
        parts=([(pre+' ',FB)] if pre else [])+[(it,fn)]
        out.append(wrap_rich(parts,size,maxw))
    return out
RAMP=[(0.25,40),(0.55,22),(0.85,8),(1.0,0)]
def state_name(base,i): return f'{base}_{i}'
def seq_cards(name,etichetta,titolo,items,starts,voice_off,D,size=42,maxw=1480,x0=170,y0=None,gap=14,titlesize=64,prefix_fn=None,items_fn=FB,hold_all=True):
    """schede blu con righe che si accendono con la voce. items: stringhe. ritorna states"""
    n=len(items); bl=[wrap_rich([(t,items_fn)],size,maxw) for t in items]
    lh=int(size*1.3); hs=[len(b)*lh+34 for b in bl]
    ty=210; tl=wrap_rich([(titolo,BR)],titlesize,1650)
    ytitle_end=ty+len(tl)*int(titlesize*1.12)+30
    y0=y0 or ytitle_end+10
    tot=sum(hs)+gap*(n-1)
    if y0+tot>1030: raise RuntimeError(f'{name}: troppo alto {y0+tot}')
    states=[]
    def render(shown,cur,ramp=None):
        img=layer(); head(img,etichetta); d=ImageDraw.Draw(img)
        yy=ty
        for ln in tl: d.text((110,yy),' '.join(w for w,_ in ln),font=font(BR,titlesize),fill=WH); yy+=int(titlesize*1.12)
        d.rectangle((110,yy+4,200,yy+10),fill=GIALLO+(255,))
        y=y0
        for i in range(n):
            if i<shown:
                al,dx=(1.0,0)
                if ramp and i==cur: al,dx=ramp[0],-ramp[1]
                card(img,(x0-60,y,x0-60+maxw+100,y+hs[i]),bl[i],size,lit=(i==cur),alpha=al,dx=dx,lh=lh)
            y+=hs[i]+gap
        return img
    states.append((0,core.save_state(render(0,-1),f'b_{name}_s')))
    for i in range(n):
        t=voice_off+starts[i]-0.05
        for j,(al,dx) in enumerate(RAMP):
            states.append((t+j*0.05,core.save_state(render(i+1,i,(al,dx)),f'b_{name}_{i}_{j}')))
        states.append((t+len(RAMP)*0.05,core.save_state(render(i+1,i),f'b_{name}_{i}_h')))
    return states
def title_card(k,titolo):
    out=[]
    def r(p,final=False):
        img=layer(); head(img,'Argomento %d di 5'%k); d=ImageDraw.Draw(img)
        yy=420
        for ln in wrap_rich([(titolo,BR)],110,1600):
            d.text((960,yy),' '.join(w for w,_ in ln),font=font(BR,110),fill=(255,255,255,int(255*p)),anchor='ma'); yy+=126
        d.rectangle((960-int(110*p),yy+14,960+int(110*p),yy+22),fill=GIALLO+(255,))
        return img
    st=[(0,core.save_state(r(0.0),f'b_tit{k}_0'))]
    for j,p in enumerate((0.3,0.6,1.0)): st.append((0.45+j*0.07,core.save_state(r(p),f'b_tit{k}_{j+1}')))
    return core.piece(f'titolo{k}',3.2,st,base='blue',audio=[(TRS,0,-6),(S+'titolo.wav',0.45,-4)])
def approf(k):
    tit,fr=c.APPROF[k]; v=voices.info(f'A{k}'); D=v['dur']+1.6+1.0
    st=seq_cards(f'a{k}','Approfondimento',tit,[a for a,_ in fr],v['starts'],1.0,D,size=40)
    return core.piece(f'approf{k}',D,st,base='blue',audio=[(TRS,0,-6),(v['path'],1.0,0)])
def pillola(k):
    t=dict(c.ARGS)[k]; v=voices.info(f'P{k}'); D=v['dur']+2.2+1.2
    st=seq_cards(f'p{k}','Pillola di ripasso',t,[a for a,_ in c.PILLOLE[k]],v['starts'],2.0,D,size=40,items_fn=FB)
    return core.piece(f'pillola{k}',D,st,base='blue',audio=[(TRS,0,-6),(S+'repaso.wav',0.4,-5),(v['path'],2.0,0)])
def quiz(k):
    t=dict(c.ARGS)[k]
    img=layer(); head(img,'Quiz'); d=ImageDraw.Draw(img)
    d.text((960,330),'QUIZ',font=font(BR,200),fill=WH,anchor='ma')
    d.rectangle((960-110,570,960+110,580),fill=GIALLO+(255,))
    y=620
    for ln in wrap_rich([(t,FB)],56,1500): d.text((960,y),' '.join(w for w,_ in ln),font=font(FB,56),fill=GIALLO+(255,),anchor='ma'); y+=70
    d.text((960,y+30),'5 domande · per continuare serve almeno l\'80%',font=font(FB,44),fill=WH,anchor='ma')
    return core.piece(f'quiz{k}',3.6,[(0,core.save_state(img,f'b_quiz{k}'))],base='blue',audio=[(S+'quiz.wav',0.5,0)],fin=0.4)
def solo_card(name,etichetta,grande,sotto,D,audio,sz=150):
    img=layer(); head(img,etichetta); d=ImageDraw.Draw(img)
    y=380
    for ln in wrap_rich([(grande,BR)],sz,1650): d.text((960,y),' '.join(w for w,_ in ln),font=font(BR,sz),fill=WH,anchor='ma'); y+=int(sz*1.1)
    d.rectangle((960-110,y+10,960+110,y+18),fill=GIALLO+(255,)); y+=70
    for ln in wrap_rich([(sotto,FB)],50,1500): d.text((960,y),' '.join(w for w,_ in ln),font=font(FB,50),fill=GIALLO+(255,),anchor='ma'); y+=64
    return core.piece(name,D,[(0,core.save_state(img,'b_'+name))],base='blue',audio=audio)

def paged(name,etichetta,titolo,items,starts,voice_off,D,per=3,size=40,maxw=1480,gap=16,first_is_intro=True):
    """items: [(prefisso,testo)], starts: tempi voce di ciascun item (starts[0] puo' essere intro)"""
    off=1 if first_is_intro else 0
    bl=[wrap_rich([(p+' ',FB),(t,FR)],size,maxw) for p,t in items]; lh=int(size*1.3); hs=[len(b)*lh+34 for b in bl]
    ty=210; tl=wrap_rich([(titolo,BR)],64,1650); y0=ty+len(tl)*72+50
    pages=[list(range(i,min(i+per,len(items)))) for i in range(0,len(items),per)]
    for pg in pages:
        if y0+sum(hs[i] for i in pg)+gap*(len(pg)-1)>1030: raise RuntimeError(f'{name}: pagina troppo alta')
    def render(page,shown,cur,ramp=None):
        img=layer(); head(img,etichetta); d=ImageDraw.Draw(img); yy=ty
        for ln in tl: d.text((110,yy),' '.join(w for w,_ in ln),font=font(BR,64),fill=WH); yy+=72
        d.rectangle((110,yy+4,200,yy+10),fill=GIALLO+(255,)); y=y0
        for i in pages[page]:
            if i<shown:
                al,dx=(1.0,0)
                if ramp and i==cur: al,dx=ramp[0],-ramp[1]
                card(img,(110,y,110+maxw+100,y+hs[i]),bl[i],size,lit=(i==cur),alpha=al,dx=dx,lh=lh)
            y+=hs[i]+gap
        return img
    st=[(0,core.save_state(render(0,0,-1),f'b_{name}_s'))]
    for i in range(len(items)):
        t=voice_off+starts[i+off]-0.05; pg=i//per
        for j,(al,dx) in enumerate(RAMP): st.append((t+j*0.05,core.save_state(render(pg,i+1,i,(al,dx)),f'b_{name}_{i}_{j}')))
        st.append((t+len(RAMP)*0.05,core.save_state(render(pg,i+1,i),f'b_{name}_{i}_h')))
    return st
def gloss():
    v=voices.info('GLOSS'); D=1.0+v['dur']+1.5
    st=paged('gloss','Glossario','I termini della lezione',[(a+':',b) for a,b,_ in c.GLOSSARIO],v['starts'],1.0,D)
    return core.piece('glossario',D,st,base='blue',audio=[(TRS,0,-6),(v['path'],1.0,0)])
def ripasso():
    v=voices.info('RIPASSO'); D=1.0+v['dur']+1.5
    st=paged('ripasso','Ripasso finale','Argomento per argomento',[(t+':',x.split(': ',1)[1] if ': ' in x else x) for t,x in c.RIPASSO.values()],v['starts'],1.0,D,size=40)
    return core.piece('ripasso',D,st,base='blue',audio=[(TRS,0,-6),(v['path'],1.0,0)])
def verifica():
    v=voices.info('VERIFICA'); D=1.4+v['dur']+2.0
    return solo_card('verifica','Verifica finale','VERIFICA FINALE','10 domande · per continuare serve almeno l\'80%',D,[(TRS,0,-6),(S+'quiz.wav',0.5,0),(v['path'],1.4,0)],sz=130)
def compiti_intro():
    return solo_card('compiti_intro','Compiti','COMPITI','I compiti del docente',3.5,[(TRS,0,-6),(S+'titolo.wav',0.4,-3)],sz=170)
def compiti():
    v=voices.info('COMPITI'); D=0.8+v['dur']+2.0; off=0.8
    items=c.COMPITI; fine=c.COMPITI_FINE
    def render(i,ramp=None):
        img=layer(); head(img,'Compiti'); d=ImageDraw.Draw(img)
        if i<len(items): lab='COMPITO %d'%(i+1); t=items[i]; sz=46
        else: lab='CONSEGNA'; t=fine; sz=56
        al,dx=(1.0,0) if not ramp else (ramp[0],-ramp[1])
        d.text((110,260),lab,font=font(BR,80),fill=WH[:3]+(int(255*al),))
        ls=wrap_rich([(t,FB)],sz,1560); lh=int(sz*1.35); h=len(ls)*lh+60
        card(img,(110+dx,360,110+1700+dx,360+h),ls,sz,lit=True,alpha=al,lh=lh,pad=30)
        return img
    st=[(0,core.save_state(render(0),'b_comp_s'))]
    # starts: [intro, c1..c4, fine]
    for i in range(len(items)+1):
        t=off+v['starts'][i+1]-0.05
        for j,(al,dx) in enumerate(RAMP): st.append((t+j*0.05,core.save_state(render(i,(al,dx)),f'b_comp_{i}_{j}')))
        st.append((t+len(RAMP)*0.05,core.save_state(render(i),f'b_comp_{i}_h')))
    return core.piece('compiti',D,st,base='blue',audio=[(TRS,0,-6),(v['path'],off,0)]),v
