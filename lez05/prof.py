import sys,os,json,re,hashlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from core import *
from lib import R
cards=json.load(open(HERE+'/cards.json')); al=json.load(open(HERE+'/align.json')); edl=json.load(open(HERE+'/edl.json'))
SRC=W+'lez5.mp4'
# card per pezzo (indici di cards.json)
RANGE={'D0':(0,4),'D1a':(5,8),'D1b':(9,11),'D2a':(12,21),'D2b':(22,37),'D3a':(38,46),'D3b':(47,67),'D3c':(68,77),
       'D4a':(78,84),'D4b':(85,90),'D5a':(91,96),'D5b':(97,127),'D6a':(128,145),'D6b':(146,162)}
IMG={5:'muscolo',9:'macello',19:'seurop',22:'tagli'}; IMGEND={'muscolo':7,'macello':10,'seurop':20,'tagli':25}
IMGH={'macello':220,'tagli':340}
LAY={'muscolo':'side','macello':'top','seurop':'imgleft','tagli':'top'}
def src2out(iv,t):
    acc=0
    for a,b in iv:
        if t<a: return acc
        if t<=b: return acc+(t-a)
        acc+=b-a
    return acc

import bisect
_segs=json.load(open(W+'trasc.json')); _tw=[]
for _s in _segs:
    _cur=None
    for _t,_w in _s['parole']:
        if _w.startswith(' ') or _cur is None:
            if _cur: _tw.append(_cur)
            _cur=[_t,_w.strip()]
        else: _cur[1]+=_w
    if _cur: _tw.append(_cur)
_tt=[x[0] for x in _tw]
_FILL=('ehm','um','uhm','eh','uh','mh','hm','mhm','e,','é,')
def snap(t):
    """porta t all'inizio della frase parlata che contiene la parola agganciata"""
    i=bisect.bisect_right(_tt,t+0.01)-1
    if i<0: return t
    j=i
    while j>0 and i-j<45:
        pw=_tw[j-1][1]
        if re.search(r'[.?!]$',pw) or _tt[j]-_tt[j-1]>1.2: break
        j-=1
    while j<i and re.sub(r'\W','',_tw[j][1].lower()) in ('ehm','um','uhm','eh','uh','mh','hm','mhm','e'): j+=1
    s=_tt[j]
    return s if t-s<=14 else t
def times(ch):
    i0,i1=RANGE[ch]; e=edl[ch]; t0=e['t0']; t1=e['t1']
    ts=[al[i]['t'] for i in range(i0,i1+1)]; sc=[al[i]['score'] for i in range(i0,i1+1)]
    n=len(ts)
    good=[k for k in range(n) if sc[k]>=0.3 and t0-1<=ts[k]<=t1]
    out=[None]*n
    for k in good: out[k]=snap(ts[k])
    out[0]=t0
    # interpolazione per parole tra ancore
    anch=[0]+[k for k in good if k>0]
    anch=sorted(set(anch))
    if anch[-1]!=n-1: anch.append(n-1); out[n-1]=out[n-1] if out[n-1] else None
    wl=[len(cards[i0+k]['t'].split()) for k in range(n)]
    for a,b in zip(anch,anch[1:]):
        ta=out[a]; tb=out[b] if out[b] is not None else t1-2.0
        tot=sum(wl[a:b]) or 1; c=0
        for k in range(a+1,b):
            c+=wl[k-1]; out[k]=ta+(tb-ta)*c/tot
    # monotonia e passo minimo 1 s
    for k in range(1,n):
        if out[k] is None: out[k]=out[k-1]+2
        out[k]=max(out[k],out[k-1]+1.0)
    out[-1]=min(out[-1],t1-1.0) if out[-1]>t1-1.0 else out[-1]
    return [max(t0,x-0.35) if k else t0 for k,x in enumerate(out)]
def groups(r,ch,page0):
    i0,i1=RANGE[ch]; txt=[cards[i]['t'] for i in range(i0,i1+1)]
    G=[];k=0
    # misuro le altezze per larghezza
    r.load(); 
    def heights(width_class):
        r.setup({'kind':'slide','label':'x','title':'x','cards':txt,'page':1,'img':({'src':''} if width_class=='img' else None)})
        return r.heights()
    H={'full':heights('full'),'img':heights('img')}
    cur_img=None
    while k<len(txt):
        i=i0+k
        if i in IMG: cur_img=IMG[i]
        lay=LAY[cur_img] if cur_img else None
        if cur_img and i>IMGEND[cur_img]: cur_img=None; lay=None
        # capienza
        if lay=='top': cap=960-(318+IMGH[cur_img]+24); w='full'
        elif lay in('side','imgleft'): cap=640; w='img'
        else: cap=650; w='full'
        hh=H[w] if lay!='imgleft' else [h*1.25 for h in H['img']]
        g=[k];tot=hh[k]
        while len(g)<3 and k+len(g)<len(txt):
            nx=k+len(g)
            if (i0+nx) in IMG: break
            if cur_img and i0+nx>IMGEND[cur_img]: break
            if tot+hh[nx]+20<=cap: tot+=hh[nx]+20; g.append(nx)
            else: break
        G.append({'cards':g,'img':cur_img,'lay':lay})
        k+=len(g)
    return G,txt
def ngroups(ch):
    with R() as r: return len(groups(r,ch,1)[0])
META={'D0':('INTRODUZIONE','Origine animale',['Carne','Prodotti ittici','Valori nutrizionali','Conservazioni']),
'D1a':('LA CARNE','La carne: struttura e tessuti',['Tessuto muscolare','Tessuto connettivo','Tessuto adiposo','Mioglobina']),
'D1b':('LA CARNE','Dalla macellazione alla tavola',['Macellazione','Resa di macellazione','Rigidità cadaverica','Frollatura']),
'D2a':('LA CLASSIFICAZIONE DELLA CARNE','Classificazione per specie, età e colore',['Vitello e vitellone','Manzo e bue','SEUROP','Carni bianche, rosse, nere']),
'D2b':('LA CLASSIFICAZIONE DELLA CARNE','I tagli e le specie di animali',['Prima categoria','Seconda categoria','Terza categoria','Selvaggina']),
'D3a':('CONSERVAZIONE E SALUMI','La conservazione della carne',['Refrigerazione','Congelamento','Carne in scatola','Nitriti e nitrati']),
'D3b':('CONSERVAZIONE E SALUMI','I prodotti di salumeria',['Salumi insaccati','Salumi non insaccati','Concia e budello','Presidi Slow Food']),
'D3c':('CONSERVAZIONE E SALUMI','La carne processata',['Carne processata','IARC','Nitrosammine','Sale e sodio']),
'D4a':('VALORE NUTRIZIONALE','Il valore nutrizionale della carne',['Alimento plastico','Ferro eme','Vitamine del gruppo B','Colesterolo e purine']),
'D4b':('SICUREZZA E SOSTENIBILITÀ','Sicurezza e sostenibilità della carne',['Tracciabilità','Zoonosi','Gas serra','Risorse idriche']),
'D5a':('I PRODOTTI ITTICI','Prodotti ittici: sicurezza e sostenibilità',['Metalli pesanti','Anisakis','Salmonella','Etichettatura']),
'D5b':('I PRODOTTI ITTICI','Classificazione e freschezza dei pesci',['Teleostei e selacei','Contenuto lipidico','Zone di pesca FAO','Freschezza']),
'D6a':('MOLLUSCHI E CROSTACEI','Freschezza, valore nutritivo e conservazione',['Molluschi vivi','Omega-3','Specie del Mediterraneo','Conservazione']),
'D6b':('MOLLUSCHI E CROSTACEI','Molluschi e crostacei',['Cefalopodi','Gasteropodi','Lamellibranchi','Macruri, brachiuri, stomatopodi'])}
def build(ch,label,title,kw,page0,ritmo_img=None):
    e=edl[ch]; iv=e['iv']; D=e['dur']
    nm='P_'+ch
    if os.path.exists(OUT+'pezzi/%s.ok'%nm): return
    ts=times(ch)
    with R() as r:
        G,txt=groups(r,ch,page0)
        evs=[]  # (t_out, gi, lit)
        for gi,g in enumerate(G):
            for k in g['cards']: evs.append((src2out(iv,ts[k]),gi,g['cards'].index(k)))
        evs.sort(key=lambda x:x[0]); evs[0]=(0.0,)+evs[0][1:]
        seq=[]; cache={}
        def png(gi,lit,p):
            key='%s_%d_%d_%d'%(nm,gi,lit,round(p*10))
            f=OUT+'png/%s.png'%key
            if not os.path.exists(f):
                g=G[gi]
                cs=[txt[k] for k in g['cards']]
                st={'kind':'slide','label':label,'title':title,'cards':cs,'tondo':True,'kw':kw,'page':page0+gi}
                if g['img']:
                    st['img']={'src':'file://'+HERE+'/assets/pdf/%s.png'%g['img']}; st['lay']=g['lay']; st['imgh']=IMGH.get(g['img'],0)
                if cache.get('gi')!=gi: r.setup(st); cache['gi']=gi
                r.shot(f,lit,p)
            return f
        T=nfr(D)
        pos=0
        for j,(t,gi,lit) in enumerate(evs):
            f0=nfr(t) if j else 0
            nxt=nfr(evs[j+1][0]) if j+1<len(evs) else T
            if nxt<=f0: continue
            L=nxt-f0
            tr=min(6,L)
            for q in range(tr): seq.append((png(gi,lit,(q+1)/6),1))
            if L-tr>0: seq.append((png(gi,lit,1.0),L-tr))
    # audio e tondo dalle sorgenti
    aud=OUT+'pezzi/%s_src.wav'%nm; tond=OUT+'pezzi/%s_tondo.mov'%nm
    nI=len(iv)
    fa=''.join('[0:a]atrim=%.4f:%.4f,asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.012,afade=t=out:st=%.4f:d=0.012[a%d];'%(a,b,max(b-a-0.012,0),i) for i,(a,b) in enumerate(iv))
    fa+=''.join('[a%d]'%i for i in range(nI))+'concat=n=%d:v=0:a=1,highpass=f=70,afftdn=nr=6:nf=-45:tn=1,aformat=sample_rates=48000:channel_layouts=stereo[ao]'%nI
    sh(['ffmpeg','-y','-v','error','-i',SRC,'-filter_complex',fa,'-map','[ao]','-c:a','pcm_s16le',aud])
    fv=''.join('[0:v]trim=%.4f:%.4f,setpts=PTS-STARTPTS[v%d];'%(a,b,i) for i,(a,b) in enumerate(iv))
    fv+=''.join('[v%d]'%i for i in range(nI))+'concat=n=%d:v=1:a=0,fps=30,crop=60:60:1196:638,scale=190:190:flags=lanczos,unsharp=5:5:0.7:5:5:0.0,eq=contrast=1.06:saturation=1.08:brightness=0.01,format=rgba[t];[1:v]format=gray[m];[t][m]alphamerge[o]'%nI
    sh(['ffmpeg','-y','-v','error','-i',SRC,'-i',HERE+'/assets/mask190.png','-filter_complex',fv,'-map','[o]','-c:v','ffv1','-pix_fmt','yuva420p',tond])
    d=finish_piece(nm,'prof',seq,aud,tondo=tond)
    open(OUT+'pezzi/%s.ok'%nm,'w').write('1')
    pages=len(G)
    print(nm,'dur %.1f'%d,'slide',pages,flush=True)
    return pages
if __name__=='__main__':
    pass
