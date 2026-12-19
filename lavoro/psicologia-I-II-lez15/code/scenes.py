import os,json,subprocess,re,numpy as np,math
from dark import *
from gfx import _d
from slides import *
import slides as SL
import prof as PR, content as C, maps as MP, mapdefs
W=PR.W; SR=48000; FPS=30; SPF=1600
VOX=W+'b/vox/'
TV={x['nome']:x['testo'] for x in json.load(open('/home/user/Lezioni/scambio/psicologia-I-II-lez15/testi_voci.json'))}
def dec(path,ch=1):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',path,'-ac',str(ch),'-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32)
J={k:dec(f'/home/user/Lezioni/kit/suoni/{k}.wav') for k in ('titolo','repaso','quiz','trans','finale')}
def norm_words(t): return re.findall(r"[a-z0-9àèéìòù]+",t.lower())
class Voce:
    def __init__(s,name):
        s.name=name; s.text=TV.get(name,'')
        p=VOX+name+'.wav'
        s.real=os.path.exists(p)
        if s.real:
            s.audio=dec(p); s.dur=len(s.audio)/SR
            s.tw=s._trans()
        else:
            n=len(s.text.split()); s.dur=n/2.55+0.5; s.audio=np.zeros(int(s.dur*SR),np.float32)
    def _trans(s):
        f=VOX+s.name+'_tr.json'
        if not os.path.exists(f):
            subprocess.run(['python3','/home/user/Lezioni/kit/tools/trascrivi.py',VOX+s.name+'.wav',VOX+s.name+'_tr'],capture_output=True)
        out=[]
        for seg in json.load(open(f)):
            cur=None
            for t,tok in seg['parole']:
                if tok.startswith(' ') or cur is None:
                    if cur: out.append(cur)
                    cur=[t,tok.strip()]
                else: cur[1]+=tok
            if cur: out.append(cur)
        return [(t,norm_words(w)) for t,w in out if norm_words(w)]
    def mark(s,snip):
        if not s.real:
            i=s.text.find(snip)
            if i<0: i=0
            return 0.2+(s.dur-0.6)*i/max(1,len(s.text))
        ws=norm_words(snip)[:3]; best=(-1,0)
        flat=[(t,w[0]) for t,w in s.tw]
        for i in range(len(flat)-len(ws)+1):
            sc=sum(1 for k,x in enumerate(ws) if flat[i+k][1]==x)
            if sc>best[0]: best=(sc,flat[i][0])
        return best[1]
def q(t): return round(t*FPS)/FPS
def mix(nf,items):
    a=np.zeros(nf*SPF,np.float32)
    for arr,off,g in items:
        o=int(off*SR); n=min(len(arr),len(a)-o)
        if n>0: a[o:o+n]+=arr[:n]*g
    return a
def fades(arr):
    n=min(len(arr)//2,int(0.03*SR))
    if n>0:
        arr=arr.copy(); arr[:n]*=np.linspace(0,1,n); arr[-n:]*=np.linspace(1,0,n)
    return arr
PAGES={}
def pageno(key):
    if key not in PAGES: PAGES[key]=len(PAGES)+1
    return PAGES[key]
DISP=[]   # (page, png path, testo)
def still(key,img,text):
    p=pageno(key)
    if not any(d[0]==p for d in DISP):
        os.makedirs(W+'b/dsp',exist_ok=True); f=W+f'b/dsp/p{p:03d}.png'; img.convert('RGB').save(f); DISP.append((p,f,text))
    return p
# ---------- slide del prof
_cache={}
SLTXT=json.load(open(W+'b/slides_text.json'))
def items(pg):
    ps=SLTXT[str(pg)]; tit=C.SLIDES[pg][0]
    ps=[p.replace(tit,'',1).strip() if i==0 else p for i,p in enumerate(ps)]
    return [p for p in ps if p and p!=tit]
def pages_of(pg):
    cards=items(pg); return cards,SL.layout(cards,maxh=620)
def slide_state(pg,item):
    """item: indice card, None, o 'x' ; ritorna (chiave, PIL image)"""
    cards,pages=pages_of(pg)
    if item in (None,'x'):
        sub=len(pages)-1 if item=='x' else 0; active=None
    else:
        sub=[i for i,p in enumerate(pages) if item in p][0]; active=item
    key=(pg,sub,active)
    t,k,kw=C.SLIDES[pg]
    pn=pageno(('slide',pg,sub))
    if key not in _cache:
        _cache[key]=slide_png(k,t,cards,pages[sub],active,pn,kw)
        if active is None or True:
            still(('slide',pg,sub),slide_png(k,t,cards,pages[sub],None,pn,kw),' '.join([t]+[cards[i] for i in pages[sub]]))
    return key,_cache[key]
CAMMASK=None
def cam_mask():
    global CAMMASK
    if CAMMASK is None:
        m=Image.new('L',(412,309),0);ImageDraw.Draw(m).rounded_rectangle((0,0,411,308),16,fill=255)
        CAMMASK=(np.array(m,np.float32)/255)[...,None]
    return CAMMASK
def cover_png(box=True,hl=None,args=True,title=True):
    im=Image.new('RGBA',(1920,1080),(255,255,255,255)); d=ImageDraw.Draw(im)
    im.alpha_composite(LOGO.resize((172,int(172*LOGO.height/LOGO.width)),Image.LANCZOS),(80,48))
    d.line((80,124,1840,124),fill=(226,232,240),width=2); d.line((80,981,1840,981),fill=(226,232,240),width=2)
    spaced(d,(80,1000),'PSICOLOGIA',font(FIGB,22),BLUE,4)
    spaced(d,(80,148),'PSICOLOGIA · VIDEOLEZIONE',font(FIGB,24),BLUE,4)
    tf=font(BRI,80); ln=wrap(d,C.TITOLO,tf,1230) if title else []
    for i,l in enumerate(ln): d.text((80,200+i*92),l,font=tf,fill=NAVY)
    ty=200+len(ln)*92
    if title: d.rounded_rectangle((80,ty+10,164,ty+16),3,fill=BLUE)
    if args:
        y=ty+50; spaced(d,(80,y),'ARGOMENTI',font(FIGB,22),BLUE,4); y+=44
        for i,a in enumerate(C.ARGS):
            d.ellipse((84,y+16,98,30+y),fill=BLUE); d.text((120,y),f'{a}',font=font(FIGS,36),fill=NAVY); y+=58
    if box: SL.right_column(im,ImageDraw.Draw(im),None)
    return im
# ---------- scena del prof
def prof_scene(name,trans=False):
    a,b=[(x[1],x[2]) for x in PR.PEZZI if x[0]==name][0]
    s,e=PR.piece_range(a,b); iv=PR.keep_intervals(s,e); parts=PR.split_cfg(iv)
    nf=PR.nframes(iv); audio=PR.audio_piece(iv)
    cum=[];c=0
    for x,y,_ in parts: cum.append(c); c+=round((y-x)*30)
    def loc(t):
        for k,(x,y,_) in enumerate(parts):
            if x-1e-6<=t<=y+1e-6: return cum[k]+round((t-x)*30)
        # t nella pausa accorciata: prendi il tratto successivo
        for k,(x,y,_) in enumerate(parts):
            if t<x: return cum[k]
        return nf-1
    # stati per fotogramma
    states=[]
    if name=='INTRO':
        key=('cover',); img=cover_png(True); still(('cover',),cover_png(False),C.TITOLO+' '+' '.join(C.ARGS))
        states=[(0,key,img)]
    else:
        for t,pg,it in C.EV[name]:
            k,im=slide_state(pg,it); states.append((max(0,loc(t)),k,im))
        if states[0][0]>0: states[0]=(0,)+states[0][1:]
    arrs={}
    def gen():
        pr=subprocess.Popen(PR.cam_cmd(iv),stdout=subprocess.PIPE,bufsize=10**8)
        msk=cam_mask(); si=0; base=None
        for f in range(nf):
            while si<len(states) and states[si][0]<=f:
                k=states[si][1]
                if k not in arrs: arrs[k]=np.array(states[si][2].convert('RGB'))
                base=arrs[k]; si+=1
            raw=pr.stdout.read(412*309*3)
            fr=base.copy()
            if len(raw)==412*309*3:
                cam=np.frombuffer(raw,np.uint8).reshape(309,412,3).astype(np.float32)
                reg=fr[148:148+309,1428:1428+412].astype(np.float32)
                fr[148:148+309,1428:1428+412]=(reg*(1-msk)+cam*msk).astype(np.uint8)
            yield fr
        pr.stdout.close(); pr.wait()
    return dict(name=name,kind='prof',frames=nf,audio=fades(audio),gen=gen,piece=(name,s,e,iv,states and [(st[0]/30,) for st in states]))
# ---------- scene animate
def dark_common(spec,voice,trans_in,trans_out,jingle=None,tail=1.0):
    lead=1.7 if (trans_in and jingle is None) else (0.7 if jingle is None else 0.5)
    return lead
def mk_scene(name,kind,dur,els,dark,audio_items,extra=None):
    nf=int(math.ceil(dur*FPS)); a=mix(nf,audio_items)
    d=dict(name=name,kind=kind,frames=nf,audio=a,gen=lambda: render(nf,els,dark))
    if extra: d.update(extra)
    return d
def title_scene(n,trans_in):
    dur=3.6; els=[El(frame_dark(),0,0,0,None,0.01)]
    d=ImageDraw.Draw(Image.new('RGBA',(10,10)))
    k=Image.new('RGBA',(1500,140),(0,0,0,0));kd=ImageDraw.Draw(k); spaced(kd,(0,10),f'ARGOMENTO {n}',font(FIGB,34),YEL,8)
    t=C.ARGS[n-1]; tf=font(BRI,88); ln=wrap(_d,t,tf,1500)
    ti=text_img(ln,tf,(255,255,255,255),lh=100)
    els+= [El(k,210,360,0.3,None,0.4,20),El(ti,210,430,0.55,None,0.5,30)]
    bar=Image.new('RGBA',(160,10),YEL); els.append(El(bar,210,430+len(ln)*100+30,0.9,None,0.4))
    still(('tit',n),Image.fromarray(next(render(1,[El(frame_dark(),0,0)]+els[:0],True))).convert('RGBA'),f'Argomento {n}: {t}')
    return mk_scene(f'T{n}','dark',dur,els,True,[(J['titolo'],0.2,0.9)])
def card_el(text,w,fs,fill=(255,255,255,255),active=False,col=NAVY,lh=None,pad=26):
    lh=lh or int(fs*1.5); fr,fb=font(FIGR,fs),font(FIGB,fs)
    h=rich(_d,(0,0),text,fr,fb,col,w-2*pad-20,lh)+2*pad
    im=panel(w,h,fill,YEL if active else None,20,6 if active else 0)
    rich(ImageDraw.Draw(im),(40+pad+20,40+pad),text,fr,fb,col,w-2*pad-20,lh)
    if active: ImageDraw.Draw(im).ellipse((40+pad-6,40+pad+14,40+pad+10,40+pad+30),fill=YEL)
    return im,h
def approf_scene(name,trans_in,trans_out):
    v=Voce(name); kick,tit,cards=C.APPROF[name]
    lead=1.7 if trans_in else 0.8; dur=lead+v.dur+(2.1 if trans_out else 1.1)
    els=[El(frame_dark(kick),0,0,0,None,0.01)]
    tf=font(BRI,64); tl=wrap(_d,tit,tf,1700); els.append(El(text_img(tl,tf,(255,255,255,255),lh=72),80,196,0.3,None,0.5,20))
    y=196+len(tl)*72+30
    times=[lead+v.mark(m)-0.2 for m,_ in cards]
    for i,(m,t) in enumerate(cards):
        im,h=card_el(t,1240,40,(255,255,255,255),True)
        im2,_=card_el(t,1240,40,(30,45,85,255),False,(215,225,245,255))
        t_in=max(0.4,times[i]); t_nx=times[i+1] if i+1<len(cards) else None
        els.append(El(im2,80-40,y-40,t_in,None,0.01))   # sotto: versione attenuata
        els.append(El(im,80-40,y-40,t_in,t_nx,0.35,24))
        y+=h+16
    # marchio decorativo a destra: numero
    ia=[(v.audio,lead,1.0)]
    if trans_in: ia.append((J['trans'],0.0,0.8))
    if trans_out: ia.append((J['trans'],dur-2.05,0.8))
    still(('app',name),Image.fromarray(next(render(1,[],True))).convert('RGBA'),tit)  # sostituita sotto
    _fix_still(('app',name),els,tit+' '+' '.join(t for _,t in cards),dark=True,at=1e6)
    return mk_scene(name,'dark',dur,els,True,ia,dict(voice=name))
def _fix_still(key,els,text,dark,at):
    p=PAGES[key]
    for i,d in enumerate(DISP):
        if d[0]==p:
            fr=next(render(1,[],dark)); 
            f=bg_dark(0) if dark else WHITE.copy()
            for e in els:
                k=e.alpha_at(at) if e.t_out is None else (1 if e.t_in<=at and False else 0)
                if e.t_out is not None: continue
                if k<=0: continue
                ya,xa=max(0,e.y),max(0,e.x); yb=min(1080,e.y+e.h);xb=min(1920,e.x+e.w)
                sub=f[ya:yb,xa:xb].astype(np.float32); al=e.a[ya-e.y:yb-e.y,xa-e.x:xb-e.x]
                f[ya:yb,xa:xb]=(sub*(1-al)+e.rgb[ya-e.y:yb-e.y,xa-e.x:xb-e.x]*al).astype(np.uint8)
            Image.fromarray(f).save(d[1]); DISP[i]=(p,d[1],text)
def map_scene(k,trans_in,pgstart=None):
    m,steps,vn=mapdefs.build()[k]; v=Voce(vn)
    lead=1.7 if trans_in else 0.8; dur=lead+v.dur+4.3
    pg=pageno(('map',k)); m.page=pg
    els=[El(m.header(),0,0,0,None,0.01)]
    # una voce può essere condivisa tra mappe: marcatori propri
    for si,(nodes,edges,snip) in enumerate(steps):
        t=lead+v.mark(snip)-0.15; tn=lead+v.mark(steps[si+1][2])-0.15 if si+1<len(steps) else lead+v.dur+0.2
        for ei in edges:
            els.append(El(m.edge_img(m.edges[ei]),0,0,max(0.3,t),None,0.35))
        for nid in nodes:
            n=m.nodes[nid]
            els.append(El(n.img(False),n.x-16,n.top-16,max(0.3,t),None,0.35,12))
            els.append(El(n.img(True),n.x-16,n.top-16,max(0.3,t),max(0.3,tn),0.25))
    still(('map',k),m.full(),m.titolo+' '+' '.join(n.text for n in m.nodes.values()))
    ia=[(v.audio,lead,1.0)]
    if trans_in: ia.append((J['trans'],0.0,0.8))
    return mk_scene('MAP_'+k,'map',dur,els,False,ia,dict(voice=vn,mapkey=k))
def pill_scene(n):
    vn=f'RIP_T{n}'; v=Voce(vn); tit,lines=C.PILL[vn]
    lead=1.2; dur=lead+v.dur+1.0
    els=[El(frame_dark('Ripasso'),0,0,0,None,0.01)]
    tf=font(BRI,60); tl=wrap(_d,tit,tf,1700); els.append(El(text_img(tl,tf,(255,255,255,255),lh=70),80,196,0.3,None,0.5,20))
    y=196+len(tl)*70+34; ts=[lead+v.mark(m)-0.2 for m,_ in lines]
    for i,(m,t) in enumerate(lines):
        im,h=card_el(f'{i+1}. {t}',1500,40,(255,255,255,255),True)
        im2,_=card_el(f'{i+1}. {t}',1500,40,(30,45,85,255),False,(215,225,245,255))
        a=max(0.4,ts[i]); b=ts[i+1] if i+1<len(lines) else None
        els.append(El(im2,40,y-40,a,None,0.01)); els.append(El(im,40,y-40,a,b,0.35,24)); y+=h+14
    still(('pill',n),Image.fromarray(next(render(1,[],True))).convert('RGBA'),tit+' '+' '.join(t for _,t in lines))
    _fix_still(('pill',n),els,tit+' '+' '.join(t for _,t in lines),True,1e6)
    return mk_scene(f'P{n}','dark',dur,els,True,[(J['repaso'],0.0,0.9),(v.audio,lead,1.0)],dict(voice=vn))
def quiz_scene(n):
    dur=4.6; els=[El(frame_dark('Quiz'),0,0,0,None,0.01)]
    tf=font(BRI,110); els.append(El(text_img(['Quiz'],tf,(255,255,255,255),lh=120),210,380,0.3,None,0.5,20))
    sf=font(FIGS,42); els.append(El(text_img([C.QUIZ[n][0].split('·')[1].strip(),'5 domande · per continuare serve almeno l\'80%'],sf,(215,225,245,255),lh=62),210,540,0.7,None,0.5,20))
    still(('quiz',n),Image.fromarray(next(render(1,[El(frame_dark('Quiz'),0,0)],True))).convert('RGBA'),C.QUIZ[n][0])
    _fix_still(('quiz',n),els,C.QUIZ[n][0],True,1e6)
    return mk_scene(f'Q{n}','dark',dur,els,True,[(J['quiz'],0.5,1.0)])
def args_scene():
    v=Voce('ARGOMENTI'); lead=0.8; dur=lead+v.dur+1.2
    els=[El(cover_png(False,args=False,title=False),0,0,0,None,0.01)]
    marks=['Primo','Secondo','Terzo']; ts=[lead+v.mark(m+':')-0.2 for m in marks]
    y=330
    d=Image.new('RGBA',(10,10))
    for i,a in enumerate(C.ARGS):
        im,h=card_el(f'{i+1} · {a}',1500,44,(255,255,255,255),True); im2,_=card_el(f'{i+1} · {a}',1500,44,(248,250,252,255),False,(71,85,105,255))
        t=max(0.4,ts[i]); nx=ts[i+1] if i+1<3 else None
        els.append(El(im2,40,y-40,t,None,0.01)); els.append(El(im,40,y-40,t,nx,0.35,20)); y+=h+22
    tf=font(BRI,70); els.insert(1,El(text_img(['Di cosa parliamo'],tf,NAVY,lh=80),80,196,0.2,None,0.5,20))
    still(('args',),Image.new('RGBA',(1920,1080),(255,255,255,255)),'Di cosa parliamo '+' '.join(C.ARGS))
    return mk_scene('ARG','white',dur,els,False,[(v.audio,lead,1.0)],dict(voice='ARGOMENTI'))
def cover_scene():
    v=Voce('BENVENUTO'); lead=0.8; dur=lead+v.dur+1.0
    img=cover_png(False,args=True)
    els=[El(img,0,0,0.0,None,0.8)]
    return mk_scene('COVER','white',dur,els,False,[(v.audio,lead,1.0)],dict(voice='BENVENUTO'))
def gloss_scene(trans_in):
    v=Voce('A6_GLOSSARIO'); lead=1.7; dur=lead+v.dur+1.2
    els=[El(frame_dark('Glossario'),0,0,0,None,0.01)]
    tf=font(BRI,64); els.append(El(text_img(['Glossario'],tf,(255,255,255,255),lh=72),80,196,0.3,None,0.5,20))
    ts=[lead+v.mark(t+':')-0.25 for t,_ in C.GLOSS]; y0=300
    for i,(t,df) in enumerate(C.GLOSS):
        col=i%2; r=i//2
        im,h=card_el(f'{t}: {df}',840,36,(255,255,255,255),True)
        im2,_=card_el(f'{t}: {df}',840,36,(30,45,85,255),False,(215,225,245,255))
        x=80+col*880; y=y0+r*168
        a=max(0.4,ts[i]); b=ts[i+1] if i+1<len(C.GLOSS) else None
        els.append(El(im2,x-40,y-40,a,None,0.01)); els.append(El(im,x-40,y-40,a,b,0.3,20))
    still(('gloss',),Image.new('RGB',(1920,1080),(11,21,48)).convert('RGBA'),'Glossario '+' '.join(f'{a}: {b}' for a,b in C.GLOSS))
    _fix_still(('gloss',),els,'Glossario '+' '.join(f'{a}: {b}' for a,b in C.GLOSS),True,1e6)
    return mk_scene('GL','dark',dur,els,True,[(J['trans'],0,0.8),(v.audio,lead,1.0)],dict(voice='A6_GLOSSARIO'))
def ripfin_scene():
    v=Voce('A6_RIPASSO_FINALE'); lead=1.7; dur=lead+v.dur+1.2
    els=[El(frame_dark('Ripasso finale'),0,0,0,None,0.01)]
    tf=font(BRI,64); els.append(El(text_img(['Ripasso finale'],tf,(255,255,255,255),lh=72),80,196,0.3,None,0.5,20))
    marks=['Introduzione alla ricerca:','L\'osservazione:','Le tecniche indirette:']; ts=[lead+v.mark(m)-0.25 for m in marks]; y=310
    for i,(t,x) in enumerate(C.RIPFIN):
        im,h=card_el(f'{t}: {x}',1700,40,(255,255,255,255),True); im2,_=card_el(f'{t}: {x}',1700,40,(30,45,85,255),False,(215,225,245,255))
        a=max(0.4,ts[i]) if i<3 else 0.4; b=ts[i+1] if i+1<3 else None
        els.append(El(im2,40,y-40,a,None,0.01)); els.append(El(im,40,y-40,a,b,0.35,20)); y+=h+22
    txt='Ripasso finale '+' '.join(f'{a}: {b}' for a,b in C.RIPFIN)
    still(('ripfin',),Image.new('RGB',(1920,1080),(11,21,48)).convert('RGBA'),txt); _fix_still(('ripfin',),els,txt,True,1e6)
    return mk_scene('RF','dark',dur,els,True,[(J['trans'],0,0.8),(v.audio,lead,1.0)],dict(voice='A6_RIPASSO_FINALE'))
def verifica_scene():
    v=Voce('A6_VERIFICA'); lead=1.7; dur=lead+v.dur+1.3
    els=[El(frame_dark('Verifica finale'),0,0,0,None,0.01)]
    tf=font(BRI,100); els.append(El(text_img(['Verifica finale'],tf,(255,255,255,255),lh=112),210,380,0.3,None,0.5,20))
    els.append(El(text_img(['10 domande · per continuare serve almeno l\'80%'],font(FIGS,42),(215,225,245,255),lh=62),210,540,0.8,None,0.5,20))
    still(('ver',),Image.new('RGB',(1920,1080),(11,21,48)).convert('RGBA'),'Verifica finale'); _fix_still(('ver',),els,'Verifica finale',True,1e6)
    return mk_scene('VER','dark',dur,els,False if False else True,[(J['trans'],0,0.8),(v.audio,lead,1.0)],dict(voice='A6_VERIFICA'))
def compiti_intro():
    els=[El(frame_dark(),0,0,0,None,0.01)]
    els.append(El(text_img(['Compiti'],font(BRI,120),(255,255,255,255),lh=130),210,400,0.3,None,0.5,20))
    return mk_scene('CI','dark',3.5,els,True,[(J['titolo'],0.2,0.9)])
def compiti_scene():
    v=Voce('COMPITI'); comp=json.load(open(W+'b/compiti.json'))['esercizi']
    lead=0.8; dur=lead+v.dur+1.2
    els=[El(frame_dark('Compiti'),0,0,0,None,0.01)]
    ts=[lead+v.mark(m+'.')-0.2 for m in C.COMP_ORD]; y=230
    for i,c in enumerate(comp):
        t=f"{C.COMP_ORD[i]}. {c['testo']}"
        im,h=card_el(t,1700,36,(255,255,255,255),True)
        a=max(0.4,ts[i]); b=ts[i+1] if i+1<len(comp) else lead+v.dur-3.0
        els.append(El(im,40,y-40,a,b,0.3,20))
    end=Image.new('RGBA',(1700,200),(0,0,0,0)); ImageDraw.Draw(end).text((0,0),"Svolgi i compiti qui sotto e premi Consegna:",font=font(FIGB,44),fill=YEL)
    ImageDraw.Draw(end).text((0,64),"arrivano al docente nel tuo quaderno dei compiti.",font=font(FIGB,44),fill=(255,255,255))
    els.append(El(end,110,450,lead+v.dur-3.0+0.3,None,0.4,20))
    txt='Compiti '+' '.join(f"{C.COMP_ORD[i]}. {c['testo']}" for i,c in enumerate(comp))
    still(('comp',),Image.new('RGB',(1920,1080),(11,21,48)).convert('RGBA'),txt)
    return mk_scene('COMP','dark',dur,els,True,[(v.audio,lead,1.0)],dict(voice='COMPITI'))
