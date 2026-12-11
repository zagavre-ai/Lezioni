# Piano di montaggio della lezione 14: costruisce la sequenza (video + audio) e la timeline.
import sys,os,json,random,hashlib,numpy as np
sys.path.insert(0,'/tmp/claude-0/s/935009257754/scratchpad/w/build')
from engine import *
import tpl
from contents import *
import voci
TESTI=dict(voci.V)
trasc=json.load(open('/tmp/claude-0/s/935009257754/scratchpad/w/lav/trasc.json'));SEG=trasc['segmenti'] if isinstance(trasc,dict) else trasc
PROF=load_stereo(f'{B}/prof_clean.wav')   # mono duplicato
PROFM=PROF[:,0].copy()
# livello del docente: -16 LUFS sul parlato
import pyloudnorm as pyln
_m=pyln.Meter(SR);PROF_GAIN=10**((-16.0-_m.integrated_loudness(PROFM[:SR*600]))/20)
HTML={};PAGE=[0];TLN=TL();DISP=[]   # DISP: pagine per la dispensa (html senza prof)
def png(html):
    h=hashlib.md5(html.encode()).hexdigest()[:16];p=f'{B}/png/{h}.png'
    HTML[p]=html;return p
def newpage():PAGE[0]+=1;return PAGE[0]
def md5(s):return hashlib.md5(s.encode()).hexdigest()
IMGP=lambda k:f'{IMG}{k}.png'
LASTV=[None];VC=[]
def KOREV(n):
    r=n+'_R2'
    if r in TESTI and os.path.exists(f'{B}/vox/{r}.wav'):n=r
    LASTV[0]=n;return voice(n,TESTI)
def idx_prefix(sents,prefixes,start=0):
    """indici delle frasi che cominciano con i prefissi, in ordine"""
    out=[];j=start
    for p in prefixes:
        while j<len(sents) and not sents[j].startswith(p):j+=1
        out.append(j if j<len(sents) else len(sents)-1);j+=1
    return out
def pv(a,v,L):
    place(a,v,L);VC.append((len(TLN.segs),LASTV[0],L))

# ---------- pezzi del docente ----------
GAPS=[(488.7,491.2),(724.0,727.9),(1189.4,1191.9)]   # pause > 2,2 s: tolta la parte centrale, ne restano ~1 s
def cuts():return [(a+0.5,b-0.5) for a,b in GAPS]
def piece_bounds(pz):
    a=pz['a']-0.15;b=pz['b']
    nxt=min([s['inizio'] for s in SEG if s['inizio']>b+0.01]+[b+1])
    e=b+min(0.6,max(0.15,nxt-b-0.2))
    return max(0,a),e
def states_for_piece(pz,pg):
    """lista di (t_inizio, png, pagina) per il docente; pg = funzione che da' un numero pagina"""
    st=[];n=pz['n'];kick=f'{n:02d} · {ARG[n-1]}'
    for blk in pz['blocks']:
        if blk[0]=='cards':
            _,tit,kws,cards=blk
            # impacchetta le card in schermate: max 3 e che entrino (630 px)
            scr=[];cur=[];h=0
            for t,c in cards:
                ch=tpl.card_h(c)
                if cur and (len(cur)>=3 or h+ch+22>600):scr.append(cur);cur=[];h=0
                cur.append((t,c));h+=ch+22
            if cur:scr.append(cur)
            for sc in scr:
                page=pg();texts=[c for _,c in sc]
                for i,(t,c) in enumerate(sc):
                    html,_=tpl.slide_text(kick,tit,texts,i,kws,page);st.append((t,png(html),page))
                DISP.append((tpl.slide_text(kick,tit,texts,None,kws,page,prof=False)[0].replace('opacity:.5','opacity:1'),page))
        else:
            _,tit,kws,imgs=blk
            for t,k,cap in imgs:
                page=pg();html=tpl.slide_image(kick,tit,IMGP(k),cap,kws,page);st.append((t,png(html),page))
                DISP.append((tpl.slide_image(kick,tit,IMGP(k),cap,kws,page,prof=False),page))
    return st
def prof_scene(name,a,b,states,xf=True,first_extra=None):
    """crea i segmenti 'prof' (atomi) per [a,b) secondi, con le pause lunghe accorciate"""
    f0=fr(a);f1=fr(b)
    # intervalli da togliere (in fotogrammi)
    rem=[(fr(c0),fr(c1)) for c0,c1 in cuts() if c0>=a and c1<=b]
    # confini degli stati
    bounds=sorted(set([f0]+[fr(t) for t,_,_ in states if f0<fr(t)<f1]+[x for r in rem for x in r]+[f1]))
    stt=sorted(states,key=lambda s:s[0])
    def png_at(f):
        cur=stt[0][1]
        for t,p,_ in stt:
            if fr(t)<=f:cur=p
        return cur
    atoms=[]
    for x0,x1 in zip(bounds[:-1],bounds[1:]):
        if any(r0<=x0 and x1<=r1 for r0,r1 in rem):continue
        atoms.append((x0,x1,png_at(x0)))
    aud=[]
    for x0,x1,_ in atoms:aud.append(PROF[x0*SPF:x1*SPF]*PROF_GAIN)
    A=np.concatenate(aud)
    k=int(0.015*SR);A[:k]*=np.linspace(0,1,k)[:,None];A[-k:]*=np.linspace(1,0,k)[:,None]
    n_tot=sum(x1-x0 for x0,x1,_ in atoms)
    # il pezzo e' un blocco unico per l'audio; i clip sono separati. dissolvenza solo alla fine del pezzo
    off=0;first=True
    for i,(x0,x1,p) in enumerate(atoms):
        n=x1-x0
        seg=TLN.add('prof',n,A[off*SPF:(off+n)*SPF],dict(k='prof',png=p,f0=x0),f'{name}' if first else f'{name}_{i}',xf=(xf and i==len(atoms)-1))
        first=False;off+=n
    return n_tot

def kore_scene(name,x,spec_frames,tail=0.9,lead=0.5,extra=None):
    pass

def sent_voice(n):return KOREV(n)

# ================= SEQUENZA =================
def build():
    pgs=newpage;tl=TLN
    sig=load_stereo(f'{KIT}/sigle/Sigla_Storia_arte_15s.mp4')
    tl.add('video',450,sig,dict(k='video',path=f'{KIT}/sigle/Sigla_Storia_arte_15s.mp4'),'SG')
    # copertina con voce di benvenuto (nessun riquadro del docente)
    pg_cov=pgs();cov=png(tpl.copertina(TITOLO,ARG,pg_cov,prof=False))
    DISP.append((tpl.copertina(TITOLO,ARG,pg_cov,prof=False),pg_cov))
    v,starts,sents,prov=KOREV('BENVENUTO');d=len(v)/SR
    n=fr(0.6+d+0.9);a=np.zeros((n*SPF,2),'float32');pv(a,v,0.6)
    tl.add('still',n,a,dict(k='still',png=cov),'CO')
    # copertina con il docente (introduzione)
    s0,e0=0.5,30.3
    p_cov=png(tpl.copertina(TITOLO,ARG,pg_cov,prof=True))
    prof_scene('D0',s0,e0,[(s0,p_cov,pg_cov)])
    for pz in PEZZI:
        idn=pz['id'];n_=pz['n']
        pgt=pgs();tt=png(tpl.dark_title(n_,ARG[n_-1],pgt));DISP.append((tpl.dark_title(n_,ARG[n_-1],pgt),pgt))
        v,starts,sents,prov=KOREV('T%d'%n_);L=0.8;ntot=fr(L+len(v)/SR+0.9)
        a=np.zeros((ntot*SPF,2),'float32');place(a,JING['titolo'],0.0,0.8);pv(a,v,L)
        tl.add('still',ntot,a,dict(k='still',png=tt),idn)
        a_,b_=piece_bounds(pz);st=states_for_piece(pz,pgs)
        prof_scene('D'+str(n_),a_,b_,st)
        approf(n_,pgs)
        pill(n_,pgs)
        quiz(n_,pgs)
    glossario_scene(pgs)
    ripasso_scene(pgs)
    mappa_scene('M1',pgs,final=True)
    verifica_scene(pgs)
    sg=load_stereo(f'{KIT}/sigle/Sigla_finale_5s_con_avviso_diritti.mp4')
    tl.add('video',150,sg,dict(k='video',path=f'{KIT}/sigle/Sigla_finale_5s_con_avviso_diritti.mp4'),'FS')
    compiti_scene(pgs)
    return tl

def approf(n,pgs):
    key=f'A{n}';v,starts,sents,prov=KOREV(key);tit,grp=APPROF[f'T{n}']
    pg=pgs();L=0.7;d=len(v)/SR;ntot=fr(L+d+1.0)
    a=np.zeros((ntot*SPF,2),'float32');pv(a,v,L)
    bullets=[g[1] for g in grp];imgs=[g[2] for g in grp];caps=[g[3] for g in grp]
    frames=[];gs=[g[0] for g in grp]
    times=[fr(L+starts[min(g,len(starts)-1)]-0.15) for g in gs]
    times[0]=0
    for i in range(len(grp)):
        f_a=times[i];f_b=times[i+1] if i+1<len(grp) else ntot
        im=None;cp=None
        for j in range(i,-1,-1):
            if imgs[j]:im=IMGP(imgs[j]);cp=caps[j];break
        frames.append((png(tpl.dark_approf(tit,bullets,i,im,cp,pg)),max(1,f_b-f_a)))
    frames[-1]=(frames[-1][0],frames[-1][1]+ (ntot-sum(x for _,x in frames)))
    DISP.append((tpl.dark_approf(tit,bullets,len(grp)-1,im,cp,pg),pg))
    TLN.add('seq',ntot,a,dict(k='seq',frames=frames),f'A{n}')

def pill(n,pgs):
    key=f'P{n}';v,starts,sents,prov=KOREV(key);lines=PILL[f'T{n}']
    pg=pgs();L=0.9;d=len(v)/SR;ntot=fr(L+d+1.0)
    a=np.zeros((ntot*SPF,2),'float32');place(a,JING['repaso'],0.0,0.8);pv(a,v,L)
    k=len(lines);ix=idx_prefix(sents,['Primo','Secondo','Terzo','Quarto','Quinto'][:k],2)
    st=[L+starts[i] for i in ix]
    tm=[0]+[fr(st[i]-0.1) for i in range(1,k)]+[ntot]
    frames=[(png(tpl.dark_lines('Ripasso',ARG[n-1],lines,i,pg,fs=40)),tm[i+1]-tm[i]) for i in range(k)]
    DISP.append((tpl.dark_lines('Ripasso',ARG[n-1],lines,k-1,pg,fs=40),pg))
    TLN.add('seq',ntot,a,dict(k='seq',frames=frames),f'PL{n}')

def quiz(n,pgs):
    pg=pgs();ntot=fr(4.9);a=np.zeros((ntot*SPF,2),'float32')
    place(a,JING['quiz'],0.5,0.8)
    p=png(tpl.quiz_card(n,pg));DISP.append((tpl.quiz_card(n,pg),pg))
    TLN.add('still',ntot,a,dict(k='still',png=p),f'Q{n}')

def mappa_scene(mk,pgs,final):
    M=MAPPE[mk];v,starts,sents,prov=KOREV(M['voce']);pg=pgs();L=0.7
    d=len(v)/SR;hold=4.0
    ntot=fr(L+d+0.5+hold);a=np.zeros((ntot*SPF,2),'float32');pv(a,v,L)
    place(a,JING['repaso'],L+d+0.4,0.5)
    order=M['order']
    ix=idx_prefix(sents,['Al centro:','Da qui parte','A sinistra:','Al centro:','A destra:'],1)
    t_steps=[fr(L+starts[i]-0.1) for i in ix]
    seqs=[(set(),None,0,t_steps[0])]
    for i,(b,ar) in enumerate(order):
        shown_i=set()
        for (bb,aa) in order[:i+1]:
            shown_i.add(bb)
            if aa:shown_i.add(aa)
        t_end=t_steps[i+1] if i+1<len(order) else fr(L+d+0.4)
        seqs.append((shown_i,b,t_steps[i],t_end))
    allb=set(M['boxes'])|set(M['arrows'])
    seqs.append((allb,None,fr(L+d+0.4),ntot))
    frames=[(png(tpl.mappa(M['title'],M['boxes'],M['arrows'],sh_,hl,pg)),t1-t0) for sh_,hl,t0,t1 in seqs]
    TLN.add('seq',ntot,a,dict(k='seq',frames=frames),'MF' if final else 'M'+mk[1])
    DISP.append((tpl.mappa(M['title'],M['boxes'],M['arrows'],allb,None,pg),pg))
    DISP.append(('MAPPA:'+mk,pg))

def glossario_scene(pgs):
    v,starts,sents,prov=KOREV('GLOSSARIO');pg=pgs();L=0.8;d=len(v)/SR;ntot=fr(L+d+1.2)
    a=np.zeros((ntot*SPF,2),'float32');place(a,JING['repaso'],0.0,0.7);pv(a,v,L)
    ix=idx_prefix(sents,[t+':' for t,_ in GLOSS],1);k=len(GLOSS)
    tm=[0]+[fr(L+starts[i]-0.1) for i in ix]+[ntot]
    frames=[(png(tpl.glossario(GLOSS,-1,pg)),tm[1]-tm[0])]
    for i in range(k):frames.append((png(tpl.glossario(GLOSS,i,pg)),tm[i+2]-tm[i+1]))
    DISP.append((tpl.glossario(GLOSS,k-1,pg),pg))
    TLN.add('seq',ntot,a,dict(k='seq',frames=frames),'GL')

def ripasso_scene(pgs):
    v,starts,sents,prov=KOREV('RIPASSO_FIN');pg=pgs();L=0.8;d=len(v)/SR;ntot=fr(L+d+1.2)
    a=np.zeros((ntot*SPF,2),'float32');place(a,JING['repaso'],0.0,0.7);pv(a,v,L)
    k=len(ARG);ix=idx_prefix(sents,['Razionalismo e Funzionalismo:','Mies van der Rohe:','Le Corbusier:','Frank Lloyd Wright:','Alvar Aalto:'],1)
    tm=[0]+[fr(L+starts[i]-0.1) for i in ix]+[ntot]
    lines=[f'{i+1}. {t}' for i,t in enumerate(ARG)]
    frames=[(png(tpl.dark_lines('Ripasso finale','Che cosa abbiamo visto',[],-1,pg,fs=40)),tm[1]-tm[0])]
    for i in range(k):frames.append((png(tpl.dark_lines('Ripasso finale','Che cosa abbiamo visto',lines,i,pg,fs=38)),tm[i+2]-tm[i+1]))
    DISP.append((tpl.dark_lines('Ripasso finale','Che cosa abbiamo visto',lines,k-1,pg,fs=38),pg))
    TLN.add('seq',ntot,a,dict(k='seq',frames=frames),'RF')

def verifica_scene(pgs):
    v,starts,sents,prov=KOREV('VERIFICA');pg=pgs()
    L=1.4;ntot=fr(L+len(v)/SR+0.9);a=np.zeros((ntot*SPF,2),'float32')
    place(a,JING['quiz'],0.5,0.8);pv(a,v,L)
    html=tpl.dark_simple('Verifica finale','Verifica finale','Dieci domande su tutta la lezione. Per proseguire serve almeno l\'80% di risposte giuste.',pg)
    p=png(html);DISP.append((html,pg))
    TLN.add('still',ntot,a,dict(k='still',png=p),'Q7')

def compiti_scene(pgs):
    pg=pgs();html=tpl.dark_simple('Compiti','Compiti','',pg);p=png(html);DISP.append((html,pg))
    a=np.zeros((105*SPF,2),'float32');place(a,JING['titolo'],0.0,0.8)
    TLN.add('still',105,a,dict(k='still',png=p),'CI')
    v,starts,sents,prov=KOREV('COMPITI');pg=pgs();L=0.8;d=len(v)/SR;ntot=fr(L+d+1.4)
    a=np.zeros((ntot*SPF,2),'float32');pv(a,v,L)
    k=len(COMPITI);fin="Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti."
    ix=idx_prefix(sents,['Primo.','Secondo.','Terzo.','Quarto.'],1)+[len(sents)-1]
    marks=[L+starts[i]-0.1 for i in ix]
    tm=[0]+[fr(m) for m in marks]+[ntot]
    frames=[(png(tpl.compiti(COMPITI,-1,pg)),tm[1]-tm[0])]
    for i in range(k):frames.append((png(tpl.compiti(COMPITI,i,pg)),tm[i+2]-tm[i+1]))
    frames.append((png(tpl.compiti(COMPITI,k-1,pg,finale=fin)),ntot-tm[k+1]))
    DISP.append((tpl.compiti(COMPITI,k-1,pg,finale=fin),pg))
    TLN.add('seq',ntot,a,dict(k='seq',frames=frames),'CP2',xf=False)
