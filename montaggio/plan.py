# Piano di montaggio della lezione 9: costruisce la sequenza (video + audio) e la timeline.
import sys,os,json,hashlib,numpy as np
sys.path.insert(0,'/tmp/w/build')
from engine import *
import tpl
from contents import *
import mapdata
_V={x['nome']:x['testo'] for x in json.load(open('/tmp/w/build/testi_voci.json'))}
if os.path.exists(f'{B}/vox/BENVENUTO_R2.wav') and 'BENVENUTO_R2' in _V:
    _V['BENVENUTO']=_V['BENVENUTO_R2'];import shutil;shutil.copy(f'{B}/vox/BENVENUTO_R2.wav',f'{B}/vox/BENVENUTO.wav')
TESTI=_V
SEGT=SEG
PROF=load_stereo(f'{B}/prof_clean.wav');PROFM=PROF[:,0].copy()
import pyloudnorm as pyln
_m=pyln.Meter(SR);PROF_GAIN=10**((-16.0-_m.integrated_loudness(PROFM[:SR*600]))/20)
HTML={};PAGE=[0];TLN=TL();DISP=[]
def png(html):
    h=hashlib.md5(html.encode()).hexdigest()[:16];p=f'{B}/png/{h}.png'
    HTML[p]=html;return p
def newpage():PAGE[0]+=1;return PAGE[0]
IMGP=lambda k:f'{IMG}{k}.png'
LASTV=[None];VC=[]
def KOREV(n):
    LASTV[0]=n;return voice(n,TESTI)
def pv(a,v,L):
    place(a,v,L);VC.append((len(TLN.segs),LASTV[0],L))

def cuts():return []
def piece_bounds(pz):
    a=sg(pz['s0'])-0.15;b=se(pz['s1'])
    nxt=min([s['inizio'] for s in SEGT if s['inizio']>b+0.01]+[b+1])
    e=b+min(0.6,max(0.15,nxt-b-0.2))
    return max(0,a),e
def states_for_piece(pz,pg):
    st=[];n=pz['n'];kick=f'{n:02d} · {KICK[n-1]}'
    for blk in pz['blocks']:
        if blk[0]=='cards':
            _,tit,kws,cards=blk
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
def prof_scene(name,a,b,states,xf=True):
    f0=fr(a);f1=fr(b)
    stt=sorted(states,key=lambda s:s[0])
    bounds=sorted(set([f0]+[fr(t) for t,_,_ in stt if f0<fr(t)<f1]+[f1]))
    def png_at(f):
        cur=stt[0][1]
        for t,p,_ in stt:
            if fr(t)<=f:cur=p
        return cur
    atoms=[(x0,x1,png_at(x0)) for x0,x1 in zip(bounds[:-1],bounds[1:])]
    A=np.concatenate([PROF[x0*SPF:x1*SPF]*PROF_GAIN for x0,x1,_ in atoms])
    k=int(0.015*SR);A[:k]*=np.linspace(0,1,k)[:,None];A[-k:]*=np.linspace(1,0,k)[:,None]
    off=0
    for i,(x0,x1,p) in enumerate(atoms):
        n=x1-x0
        TLN.add('prof',n,A[off*SPF:(off+n)*SPF],dict(k='prof',png=p,f0=x0),name if i==0 else f'{name}_{i}',xf=(xf and i==len(atoms)-1))
        off+=n

PIECES={1:['T1'],2:['T2'],3:['T3','T3b'],4:['T4']}
PBYID={p['id']:p for p in PEZZI}
APPR_AFTER={'T1':'A1','T2':'A2','T3':'A3','T3b':'A3B','T4':'A4'}
def build():
    pgs=newpage;tl=TLN
    sig=load_stereo(f'{KIT}/sigle/Sigla_Storia_arte_15s.mp4')
    tl.add('video',450,sig,dict(k='video',path=f'{KIT}/sigle/Sigla_Storia_arte_15s.mp4'),'SG')
    pg_cov=pgs()
    cov=png(tpl.copertina(TITOLO,ARG,pg_cov,prof=False))
    DISP.append((tpl.copertina(TITOLO,ARG,pg_cov,prof=False),pg_cov))
    v,starts,sents,prov=KOREV('BENVENUTO');d=len(v)/SR
    n=fr(0.6+d+0.9);a=np.zeros((n*SPF,2),'float32');pv(a,v,0.6)
    tl.add('still',n,a,dict(k='still',png=cov),'CO')
    # introduzione del docente sulla copertina
    p_cov=png(tpl.copertina(TITOLO,ARG,pg_cov,prof=True))
    prof_scene('D0',sg(0)-0.15,se(14)+0.5,[(0,p_cov,pg_cov)])
    # slide degli argomenti
    pg_arg=pgs();v,starts,sents,prov=KOREV('ARGOMENTI')
    n=fr(0.6+len(v)/SR+1.0);a=np.zeros((n*SPF,2),'float32');pv(a,v,0.6)
    marks=[0.0]+[0.6+s-0.1 for s in starts[1:]]+[n/FPS]
    idx=[None]+list(range(len(ARG)))
    frames=[]
    for i in range(len(marks)-1):
        f_a=fr(marks[i]);f_b=fr(marks[i+1]) if i<len(marks)-2 else n
        act=idx[i] if i<len(idx) else None
        frames.append((png(tpl.argomenti_slide(ARG,act,pg_arg)),max(1,f_b-f_a)))
    frames[-1]=(frames[-1][0],frames[-1][1]+(n-sum(x for _,x in frames)))
    DISP.append((tpl.argomenti_slide(ARG,None,pg_arg),pg_arg))
    tl.add('seq',n,a,dict(k='seq',frames=frames),'AR')
    for n_ in range(1,5):
        pgt=pgs();tt=png(tpl.dark_title(n_,ARG[n_-1],pgt));DISP.append((tpl.dark_title(n_,ARG[n_-1],pgt),pgt))
        a=np.zeros((120*SPF,2),'float32');place(a,JING['titolo'],0.0,0.8)
        tl.add('still',120,a,dict(k='still',png=tt),f'T{n_}')
        for pid in PIECES[n_]:
            pz=PBYID[pid];a_,b_=piece_bounds(pz);st=states_for_piece(pz,pgs)
            prof_scene('D'+pid,a_,b_,st)
            approf(APPR_AFTER[pid],pgs)
        if n_==1:mappa_scene('M1',pgs)
        if n_==2:mappa_scene('M2',pgs)
        pill(n_,pgs);quiz(n_,pgs)
    glossario_scene(pgs);ripasso_scene(pgs);mappa_finale(pgs);verifica_scene(pgs)
    sg_=load_stereo(f'{KIT}/sigle/Sigla_finale_5s_con_avviso_diritti.mp4')
    tl.add('video',150,sg_,dict(k='video',path=f'{KIT}/sigle/Sigla_finale_5s_con_avviso_diritti.mp4'),'FS')
    compiti_scene(pgs)
    return tl

def approf(key,pgs):
    v,starts,sents,prov=KOREV(APPR_VOCE[key]);tit,grp=APPROF[key]
    pg=pgs();L=0.7;d=len(v)/SR;ntot=fr(L+d+1.0)
    a=np.zeros((ntot*SPF,2),'float32');pv(a,v,L)
    bullets=[g[1] for g in grp];imgs=[g[2] for g in grp];caps=[g[3] for g in grp]
    wide=not any(imgs);frames=[]
    times=[fr(L+starts[min(g[0],len(starts)-1)]-0.15) for g in grp];times[0]=0
    im=cp=None
    for i in range(len(grp)):
        f_a=times[i];f_b=times[i+1] if i+1<len(grp) else ntot
        im=cp=None
        for j in range(i,-1,-1):
            if imgs[j]:im=IMGP(imgs[j]);cp=caps[j];break
        frames.append((png(tpl.dark_approf(tit,bullets,i,im,cp,pg,wide)),f_b-f_a))
    DISP.append((tpl.dark_approf(tit,bullets,len(grp)-1,im,cp,pg,wide),pg))
    TLN.add('seq',ntot,a,dict(k='seq',frames=frames),'A'+key[1:])

def pill(n,pgs):
    v,starts,sents,prov=KOREV(f'PILLOLA_{n}');lines=PILL[n]
    pg=pgs();L=0.9;d=len(v)/SR;ntot=fr(L+d+1.0)
    a=np.zeros((ntot*SPF,2),'float32');place(a,JING['repaso'],0.0,0.8);pv(a,v,L)
    k=len(lines);st=[L+starts[min(i,len(starts)-1)] for i in range(k)]
    tm=[0]+[fr(st[i]-0.1) for i in range(1,k)]+[ntot]
    frames=[(png(tpl.dark_lines('Ripasso',ARG[n-1],lines,i,pg,fs=40)),tm[i+1]-tm[i]) for i in range(k)]
    DISP.append((tpl.dark_lines('Ripasso',ARG[n-1],lines,k-1,pg,fs=40),pg))
    TLN.add('seq',ntot,a,dict(k='seq',frames=frames),f'PL{n}')

def quiz(n,pgs):
    v,starts,sents,prov=KOREV('QUIZ');pg=pgs()
    L=1.4;ntot=fr(L+len(v)/SR+0.9);a=np.zeros((ntot*SPF,2),'float32')
    place(a,JING['quiz'],0.5,0.8);pv(a,v,L)
    p=png(tpl.quiz_card(n,pg));DISP.append((tpl.quiz_card(n,pg),pg))
    TLN.add('still',ntot,a,dict(k='still',png=p),f'Q{n}')

def _steps(M,starts,L):
    """un passo per frase della voce: (t_inizio, scatola/e accese, scatole e frecce visibili)"""
    shown=set();out=[]
    for si,bxs,ars in M['steps']:
        shown|=set(bxs)|set(ars);out.append((fr(L+starts[min(si,len(starts)-1)]-0.1),set(bxs),set(shown)))
    return out
def mappa_scene(mk,pgs):
    M=mapdata.MAPPE[mk];v,starts,sents,prov=KOREV(M['voce']);pg=pgs();L=0.7
    d=len(v)/SR;hold=4.0
    ntot=fr(L+d+0.5+hold);a=np.zeros((ntot*SPF,2),'float32');pv(a,v,L)
    place(a,JING['repaso'],L+d+0.4,0.5)
    stp=_steps(M,starts,L);frames=[]
    t_end=fr(L+d+0.4)
    frames.append((png(tpl.mappa(M['title'],M['boxes'],M['arrows'],set(),None,pg)),stp[0][0]))
    for i,(t0,hl,sh) in enumerate(stp):
        t1=stp[i+1][0] if i+1<len(stp) else t_end
        frames.append((png(tpl.mappa(M['title'],M['boxes'],M['arrows'],sh,hl,pg)),t1-t0))
    allb=set(M['boxes'])|set(M['arrows'])
    frames.append((png(tpl.mappa(M['title'],M['boxes'],M['arrows'],allb,None,pg)),ntot-t_end))
    TLN.add('seq',ntot,a,dict(k='seq',frames=frames),'M'+mk[1])
    DISP.append((tpl.mappa(M['title'],M['boxes'],M['arrows'],allb,None,pg),pg));DISP.append(('MAPPA:'+mk,pg))

def mappa_finale(pgs):
    v,starts,sents,prov=KOREV('MAPPA_FINALE');pg=pgs();L=0.7;d=len(v)/SR;hold=4.0
    ntot=fr(L+d+0.5+hold);a=np.zeros((ntot*SPF,2),'float32');pv(a,v,L)
    place(a,JING['repaso'],L+d+0.4,0.5)
    t1=fr(L+starts[1]-0.1);t2=fr(L+starts[2]-0.1);t_end=fr(L+d+0.4)
    def full(mk):
        M=mapdata.MAPPE[mk];return png(tpl.mappa(M['title'],M['boxes'],M['arrows'],set(M['boxes'])|set(M['arrows']),None,pg))
    frames=[(full('M1'),t2-0),(full('M2'),ntot-t2)]
    TLN.add('seq',ntot,a,dict(k='seq',frames=frames),'MF')

def glossario_scene(pgs):
    v,starts,sents,prov=KOREV('GLOSSARIO');L=0.8;d=len(v)/SR;ntot=fr(L+d+1.2)
    a=np.zeros((ntot*SPF,2),'float32');place(a,JING['repaso'],0.0,0.7);pv(a,v,L)
    k=len(GLOSS);tm=[0]+[fr(L+starts[1+i]-0.1) for i in range(k)]+[ntot]
    pgA=pgs();pgB=pgs()
    frames=[(png(tpl.glossario(GLOSS,-1,pgA)),tm[1]-tm[0])]
    for i in range(k):
        frames.append((png(tpl.glossario(GLOSS,i,pgA if i<6 else pgB)),tm[i+2]-tm[i+1]))
    DISP.append((tpl.glossario(GLOSS,5,pgA),pgA));DISP.append((tpl.glossario(GLOSS,k-1,pgB),pgB))
    TLN.add('seq',ntot,a,dict(k='seq',frames=frames),'GL')

def ripasso_scene(pgs):
    v,starts,sents,prov=KOREV('RIPASSO_FINALE');pg=pgs();L=0.8;d=len(v)/SR;ntot=fr(L+d+1.2)
    a=np.zeros((ntot*SPF,2),'float32');place(a,JING['repaso'],0.0,0.7);pv(a,v,L)
    k=len(ARG);tm=[0]+[fr(L+starts[1+i]-0.1) for i in range(k)]+[ntot]
    lines=[f'{i+1}. {t}' for i,t in enumerate(ARG)]
    frames=[(png(tpl.dark_lines('Ripasso finale','Che cosa abbiamo visto',[],-1,pg,fs=40)),tm[1]-tm[0])]
    for i in range(k):
        frames.append((png(tpl.dark_lines('Ripasso finale','Che cosa abbiamo visto',lines,i,pg,fs=40)),tm[i+2]-tm[i+1]))
    DISP.append((tpl.dark_lines('Ripasso finale','Che cosa abbiamo visto',lines,k-1,pg,fs=40),pg))
    TLN.add('seq',ntot,a,dict(k='seq',frames=frames),'RF')

def verifica_scene(pgs):
    v,starts,sents,prov=KOREV('VERIFICA');pg=pgs()
    L=1.4;ntot=fr(L+len(v)/SR+0.9);a=np.zeros((ntot*SPF,2),'float32')
    place(a,JING['quiz'],0.5,0.8);pv(a,v,L)
    html=tpl.dark_simple('Verifica finale','Verifica finale',"Dieci domande su tutta la lezione. Per superarla serve almeno l'80% di risposte giuste.",pg)
    p=png(html);DISP.append((html,pg))
    TLN.add('still',ntot,a,dict(k='still',png=p),'Q5')

def compiti_scene(pgs):
    pg=pgs();html=tpl.dark_simple('Compiti','Compiti','',pg);p=png(html);DISP.append((html,pg))
    a=np.zeros((105*SPF,2),'float32');place(a,JING['titolo'],0.0,0.8)
    TLN.add('still',105,a,dict(k='still',png=p),'CI')
    v,starts,sents,prov=KOREV('COMPITI');pg=pgs();L=0.8;d=len(v)/SR;ntot=fr(L+d+1.4)
    a=np.zeros((ntot*SPF,2),'float32');pv(a,v,L)
    k=len(COMPITI);fin="Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti."
    idx=[i for i,s in enumerate(sents) if s.split(':')[0] in ('Primo','Secondo','Terzo','Quarto')]
    assert len(idx)==k,(idx,sents[:3])
    marks=[L+starts[i]-0.1 for i in idx]+[L+starts[-1]-0.1]
    tm=[0]+[fr(m) for m in marks]+[ntot]
    frames=[(png(tpl.compiti(COMPITI,-1,pg)),tm[1]-tm[0])]
    for i in range(k):frames.append((png(tpl.compiti(COMPITI,i,pg)),tm[i+2]-tm[i+1]))
    frames.append((png(tpl.compiti(COMPITI,k-1,pg,finale=fin)),ntot-tm[k+1]))
    DISP.append((tpl.compiti(COMPITI,k-1,pg,finale=fin),pg))
    TLN.add('seq',ntot,a,dict(k='seq',frames=frames),'CP2',xf=False)
