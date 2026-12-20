import sys,os,json,re,subprocess,wave;sys.path.insert(0,'/home/user/w/lib')
import numpy as np
from lib import *
from plan import norm
WK='/home/user/w/work/';VOX=WK+'vox/';SND='/home/user/Lezioni/kit/suoni/';SR=48000
os.makedirs(WK+'ins/',exist_ok=True);os.makedirs(VOX,exist_ok=True)
TX={v['nome']:v['testo'] for v in json.load(open('/home/user/w/dati/testi_voci.json'))}
def rd_audio(path):
    r=subprocess.run(['ffmpeg','-v','error','-i',path,'-vn','-ar','48000','-ac','2','-f','s16le','-'],capture_output=True)
    return np.frombuffer(r.stdout,np.int16).reshape(-1,2).copy()
def jingle(n):return rd_audio(SND+n+'.wav')
def voice(name):
    p=VOX+name+'.wav'
    if os.path.exists(p):
        a=rd_audio(p);real=True
    else:
        n=len(TX[name].split());a=np.zeros((int(n/2.5*SR),2),np.int16);real=False
    return a,real
def asr_words(name):
    j=VOX+name+'.json'
    if not os.path.exists(j):
        subprocess.run([sys.executable,'/home/user/w/tools/trascrivi.py',VOX+name+'.wav',VOX+name],capture_output=True)
    d=json.load(open(j));out=[]
    for s in d:
        cur=None
        for t,w in s['parole']:
            if w.startswith(' ') or cur is None:
                if cur:out.append(tuple(cur))
                cur=[float(t),w.strip()]
            else:cur[1]+=w
        if cur:out.append(tuple(cur))
    return out
def tokens(text):return re.findall(r"[\wàèéìòùÀÈÉÌÒÙ'’]+",text)
class VT:
    """maps word index in the source text to time in the voice"""
    def __init__(s,name):
        s.name=name;s.txt=tokens(TX[name]);s.a,s.real=voice(name);s.dur=len(s.a)/SR
        s.asr=asr_words(name) if s.real else None
    def t(s,i):
        n=len(s.txt)
        if s.asr:
            j=min(len(s.asr)-1,int(round(i*len(s.asr)/n)));return s.asr[j][0]
        return i/n*s.dur
    def find(s,phrase,cur=0):
        ph=[norm(x) for x in tokens(phrase)][:3];tx=[norm(x) for x in s.txt]
        for i in range(cur,len(tx)-len(ph)+1):
            if tx[i:i+len(ph)]==ph:return i
        for i in range(cur,len(tx)):
            if tx[i]==ph[0]:return i
        return cur
def sentences(text):
    parts=re.split(r'(?<=[\.\?\!])\s+',text.strip());out=[]
    for p in parts:
        if out and len(p.split())<5:out[-1]+=' '+p
        else:out.append(p)
    return out
def sent_times(vt,sents):
    idx=0;ts=[]
    for s in sents:
        ts.append(vt.t(idx));idx+=len(tokens(s))
    return ts
class Piece:
    def __init__(s,name,dur,video,audio,kind):s.name,s.dur,s.video,s.audio,s.kind=name,dur,video,audio,kind
def mix(dur,items):
    n=int(round(dur*SR));out=np.zeros((n,2),np.float32)
    for t,a,g in items:
        i=int(t*SR);m=min(len(a),n-i)
        if m>0:out[i:i+m]+=a[:m].astype(np.float32)*g
    return np.clip(out,-32768,32767).astype(np.int16)
def vfade(a):
    a=a.astype(np.float32);k=int(.03*SR)
    if len(a)>2*k:
        a[:k]*=np.linspace(0,1,k)[:,None];a[-k:]*=np.linspace(1,0,k)[:,None]
    return a
# ---- dark cards
def dark_text(lines):pass
def piece_title(n,nome):
    dur=4.0;sp=[]
    sp.append(Sprite(text_sprite('ARGOMENTO %d'%n,FB(34),(120,190,255),sp=6),160,360,.3))
    sp.append(Sprite(text_sprite(nome,BR(112),(255,255,255),maxw=1500,lh=128),160,430,.6,din=.6))
    im=Image.new('RGBA',(200,8),(0,0,0,0));ImageDraw.Draw(im).rounded_rectangle((0,0,199,7),4,fill=YEL);sp.append(Sprite(im,160,410,.5,anim=None))
    out=WK+'ins/T%d.mp4'%n;render_scene(out,dur,sp,'dark',fadecol=(255,255,255))
    return Piece('T%d'%n,dur,out,mix(dur,[(0.2,jingle('titolo'),0.9)]),'titolo')
def card_sprite(text,w,state,fs=40,dark=False):
    h=card_h(text,w,fs);im=Image.new('RGBA',(w+60,h+60),(0,0,0,0))
    if dark:
        d=ImageDraw.Draw(im,'RGBA');lines=card_lines(text,w,fs)
        d.rounded_rectangle((30,30,30+w,30+h),18,fill=(255,255,255,26 if state!='active' else 40),outline=YEL+(255,) if state=='active' else (255,255,255,60),width=5 if state=='active' else 2)
        ty=30+CARD_PAD
        for ln in lines:
            cx=30+CARD_PAD+34
            for wd,b in ln:
                f=FB(fs) if b else FM(fs);col=(255,255,255) if state=='active' else (170,185,210)
                d.text((cx,ty),wd,font=f,fill=(150,205,255) if b and state=='active' else col);cx+=f.getlength(wd+' ')
            ty+=fs+14
        if state=='active':d.ellipse((30+22,30+h//2-9,30+40,30+h//2+9),fill=YEL)
    else:
        tmp=Image.new('RGBA',(w+60,h+60),(255,255,255,0));
        # draw_card draws at x,y on given image
        draw_card(tmp,30,30,w,text,state,fs);im=tmp
    return im,h
def paged_cards(sents,times,x,y0,width,fs,base_dur,dark,page_h,gap=22,t_off=0):
    """returns sprites; cards appear when spoken; pages replaced when full"""
    sp=[];page=[];cur_h=0;pages=[]
    for i,s in enumerate(sents):
        h=card_h(s,width,fs)+gap
        if page and cur_h+h>page_h:pages.append(page);page=[];cur_h=0
        page.append(i);cur_h+=h
    pages.append(page)
    for pi,pg in enumerate(pages):
        t_end=times[pages[pi+1][0]] if pi+1<len(pages) else None
        y=y0
        for k,i in enumerate(pg):
            a,h=card_sprite(sents[i],width,'active',fs,dark);d_,_=card_sprite(sents[i],width,'dim',fs,dark)
            nxt=times[i+1] if i+1<len(sents) else None
            var=[(times[i],a)]
            if nxt is not None:var.append((nxt,d_))
            sp.append(Sprite(a,x-30,y-30,times[i]+t_off,t1=t_end,variants=var))
            y+=h+gap
    return sp
def piece_approf(n,nome):
    vt=VT('A%d_APPROF'%n);sents=sentences(TX['A%d_APPROF'%n]);t0=0.8
    ts=[t0+t for t in sent_times(vt,sents)];dur=ts[-1]+max(vt.dur-sent_times(vt,sents)[-1],2)+0.8
    base=frame_white('Approfondimento · %s'%nome,'Approfondimento',0,None,prof=False)
    d=ImageDraw.Draw(base)
    sp=paged_cards(sents,ts,80,335,1760,40,dur,False,630)
    out=WK+'ins/A%d.mp4'%n;render_scene(out,dur,sp,'white',base=base)
    return Piece('A%d'%n,dur,out,mix(dur,[(t0,vfade(vt.a),1.0)]),'approf')
def piece_pill(n,nome):
    vt=VT('A%d_RIPASSO'%n);sents=sentences(TX['A%d_RIPASSO'%n]);t0=1.3
    st=sent_times(vt,sents);ts=[t0+t for t in st];dur=ts[-1]+max(vt.dur-st[-1],2)+0.8
    sp=[Sprite(text_sprite('PILLOLA DI RIPASSO',FB(30),(255,200,60),sp=6),80,170,.2),
        Sprite(text_sprite('RIPASSO',BR(150),(255,255,255)),80,230,.4),
        Sprite(text_sprite(nome,BR(52),(120,200,255),maxw=700,lh=62),80,430,.6)]
    sp+=paged_cards(sents,ts,860,160,980,36,dur,True,780,gap=16)
    out=WK+'ins/R%d.mp4'%n;render_scene(out,dur,sp,'dark')
    base=mix(dur,[(0.1,jingle('repaso'),0.9),(t0,vfade(vt.a),1.0)])
    return Piece('R%d'%n,dur,out,base,'pill')
def piece_quiz(n,nome):
    dur=5.0
    sp=[Sprite(text_sprite('QUIZ',FB(34),(255,200,60),sp=8),160,330,.3),
        Sprite(text_sprite(nome,BR(100),(255,255,255),maxw=1500,lh=116),160,390,.5,din=.6),
        Sprite(text_sprite("5 domande · per continuare serve almeno l'80% di risposte giuste",FM(36),(170,200,235),maxw=1500),160,720,1.2)]
    out=WK+'ins/Q%d.mp4'%n;render_scene(out,dur,sp,'dark')
    return Piece('Q%d'%n,dur,out,mix(dur,[(0.5,jingle('quiz'),1.0)]),'quiz')
def piece_verifica():
    dur=5.0
    sp=[Sprite(text_sprite('VERIFICA DI SBARRAMENTO',FB(34),(255,200,60),sp=8),160,330,.3),
        Sprite(text_sprite('Verifica finale',BR(110),(255,255,255)),160,390,.5,din=.6),
        Sprite(text_sprite("10 domande · per superarla serve almeno l'80% di risposte giuste",FM(36),(170,200,235),maxw=1500),160,720,1.2)]
    out=WK+'ins/V.mp4';render_scene(out,dur,sp,'dark')
    return Piece('V',dur,out,mix(dur,[(0.5,jingle('quiz'),1.0)]),'verifica')
GLOS=[('Norma sociale','Regola, scritta o non scritta, che stabilisce come comportarsi nella società.'),
('Istituzione','Insieme di norme tra loro coordinate che regolano un ambito di vita.'),
('Status','La posizione ricoperta da un individuo in un\'istituzione.'),
('Ruolo','Ciò che la società si aspetta da chi ha quello status.'),
('Burocrazia','Il modello tipico delle organizzazioni moderne, teorizzato da Max Weber.'),
('Devianza','Comportamento che si allontana dalle norme e dalle leggi.'),
('Etichettamento','Il processo con cui la società definisce deviante una persona.'),
('Controllo sociale','I meccanismi che inducono le persone a rispettare le regole.'),
('Istituzione totale','Struttura che si impadronisce interamente del tempo di chi vi risiede.')]
def gcard(term,defn,active):
    w,h=560,250;im=Image.new('RGBA',(w+20,h+20),(0,0,0,0));d=ImageDraw.Draw(im,'RGBA')
    d.rounded_rectangle((10,10,10+w,10+h),18,fill=(255,255,255,40 if active else 22),outline=YEL+(255,) if active else (255,255,255,60),width=5 if active else 2)
    d.text((38,30),term,font=BR(44),fill=(255,255,255) if active else (200,212,232))
    lines=[' '.join(x for x,_ in l) for l in wrap([(x,False) for x in defn.split()],lambda b:FM(30),w-56)]
    for i,l in enumerate(lines):d.text((38,100+i*40),l,font=FM(30),fill=(235,240,250) if active else (160,175,200))
    return im
def piece_glossario():
    vt=VT('G_GLOSSARIO');sents=sentences(TX['G_GLOSSARIO']);t0=0.8
    st=[t0+t for t in sent_times(vt,sents)];dur=st[-1]+max(vt.dur-(st[-1]-t0),2)+1.0
    sp=[Sprite(text_sprite('GLOSSARIO',BR(96),(255,255,255)),80,90,.3)]
    pages=[GLOS[:6],GLOS[6:]];tpg=[st[1],st[7]]
    for pi,pg in enumerate(pages):
        for k,(te,de) in enumerate(pg):
            gi=GLOS.index((te,de));ta=st[1+gi];nxt=st[2+gi] if 2+gi<len(st) else None
            x=80+(k%3)*600;y=290+(k//3)*320
            sp.append(Sprite(gcard(te,de,True),x-10,y-10,ta,t1=(st[7] if pi==0 else None),variants=[(ta,gcard(te,de,True))]+([(nxt,gcard(te,de,False))] if nxt else [])))
    out=WK+'ins/G.mp4';render_scene(out,dur,sp,'dark')
    return Piece('G',dur,out,mix(dur,[(t0,vfade(vt.a),1.0)]),'glossario')
def piece_ripasso_finale():
    vt=VT('G_RIPASSO_FINALE');full=sentences(TX['G_RIPASSO_FINALE']);t0=0.8
    st=[t0+t for t in sent_times(vt,full)];dur=st[-1]+max(vt.dur-(st[-1]-t0),2)+1.0
    cards=[re.sub(r'^(Prima|Seconda|Terza|Quarta|Quinta|Sesta):\s*','',s) for s in full[1:]]
    sp=[Sprite(text_sprite('RIPASSO FINALE',BR(84),(255,255,255)),80,60,.3)]
    sp+=paged_cards(cards,st[1:],80,190,1760,34,dur,True,800,gap=14)
    out=WK+'ins/RF.mp4';render_scene(out,dur,sp,'dark')
    return Piece('RF',dur,out,mix(dur,[(0.1,jingle('repaso'),0.8),(t0,vfade(vt.a),1.0)]),'ripasso_finale')
COMPITI=[]
def piece_compiti():
    vt=VT('Z_COMPITI');txt=TX['Z_COMPITI']
    parts=re.split(r'(?<=\.)\s+(?=Compito |Svolgi)',txt)
    cards=[re.sub(r'^Compito (uno|due|tre|quattro)\.\s*','',p) for p in parts]
    st=[];idx=0
    for p in parts:st.append(vt.t(idx));idx+=len(tokens(p))
    t0=0.6;st=[t0+t for t in st];dur=st[-1]+max(vt.dur-(st[-1]-t0),2)+1.0
    # screen text: use prof's exact words with digits
    nums=['1','2','3','4']
    ex=json.load(open('/home/user/w/out/compiti.json'))['esercizi']
    cards=[e['testo'] for e in ex]+[cards[-1]]
    sp=[Sprite(text_sprite('COMPITI',BR(84),(255,255,255)),80,60,.2)]
    for i,c in enumerate(cards):
        lab=('Compito %s'%nums[i]) if i<4 else 'Consegna'
        t1=st[i+1] if i+1<len(cards) else None
        im,h=card_sprite(c,1760,'active',38,True)
        lb=text_sprite(lab.upper(),FB(30),(255,200,60),sp=6)
        sp.append(Sprite(lb,80,200,st[i],t1=t1))
        sp.append(Sprite(im,50,250,st[i],t1=t1))
    out=WK+'ins/Z.mp4';render_scene(out,dur,sp,'dark')
    return Piece('Z',dur,out,mix(dur,[(t0,vfade(vt.a),1.0)]),'compiti')
def piece_intro_compiti():
    dur=3.5;sp=[Sprite(text_sprite('COMPITI',BR(150),(255,255,255)),160,430,.3,din=.6)]
    out=WK+'ins/IC.mp4';render_scene(out,dur,sp,'dark')
    return Piece('IC',dur,out,mix(dur,[(0.1,jingle('titolo'),1.0)]),'intro_compiti')
def piece_mp4(name,path,kind):
    out=WK+'ins/%s.mp4'%name
    subprocess.run(['ffmpeg','-v','error','-y','-i',path,'-an','-vf','scale=1920:1080:flags=lanczos,fps=30,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','19','-g','60',out],check=True)
    a=rd_audio(path);dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',out],capture_output=True,text=True).stdout)
    return Piece(name,dur,out,a[:int(dur*SR)],kind)
def piece_cover_welcome():
    vt=VT('A0_BENVENUTO');t0=0.8;dur=t0+vt.dur+0.8
    base=Image.open(WK+'cover_noprof.png').convert('RGBA')
    sp=[]
    out=WK+'ins/C0.mp4';render_scene(out,dur,sp,'white',base=base)
    return Piece('C0',dur,out,mix(dur,[(t0,vfade(vt.a),1.0)]),'cover')
