import json, re, unicodedata, difflib, sys
sys.path.insert(0,'/home/work/lib')
from taglia import mappa
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    return re.sub(r'[^a-z0-9]','',s)
KEEP={i:json.load(open(f'/home/work/trasc/keep{i}.json'))['keep'] for i in (1,2)}
F={i:mappa(KEEP[i])[0] for i in (1,2)}
TR={i:json.load(open(f'/home/work/trasc/v{i}.json')) for i in (1,2)}
def parole(i):
    W=[]
    for s in TR[i]:
        for t,p in s['parole']:
            if p.startswith(' ') or not W or p.strip() in ('.',',','?','!',':',';',"'"):
                if p.strip() in ('.',',','?','!',':',';') : continue
                W.append([t,p.strip()])
            else: W[-1][1]+=p
    return W
WORDS={i:parole(i) for i in (1,2)}
def topic_words(T):
    """parole del tema con tempo nel video pulito del tema (secondi dall'inizio del tema); restituisce (lista, durata, pezzi_puliti)"""
    out=[]; off=0.0; pz=[]
    for vid,s,e in T['pezzi']:
        segs=TR[vid]
        a=min(segs,key=lambda x:abs(x['inizio']-s))['inizio']; b=min(segs,key=lambda x:abs(x['fine']-e))['fine']
        a_cut=max(0,a-0.12); b_cut=b+0.30
        ca=F[vid](a_cut); cb=F[vid](b_cut)
        for t,w in WORDS[vid]:
            if a_cut<=t<=b_cut: out.append((F[vid](t)-ca+off,w))
        pz.append((vid,ca,cb,off)); off+=cb-ca
    return out,off,pz
def sim(a,b):
    if a==b: return 1.0
    if len(a)>=5 and len(b)>=5 and a[:5]==b[:5]: return 0.9
    return difflib.SequenceMatcher(None,a,b).ratio()
def tokens(t):
    return [n for n in (norm(x) for x in re.split(r'\s+',t)) if len(n)>=4]
def allinea(cards,words,soglia=0.45):
    """cards: lista di testi; restituisce tempo di inizio di ciascuna (monotono)"""
    nw=[norm(w) for _,w in words]; times=[t for t,_ in words]; res=[]; p0=0
    for text in cards:
        tk=tokens(text)
        if not tk: res.append(None); continue
        L=max(8,int(len(tk)*1.5)+6); best=(0,None)
        for p in range(p0,len(nw)):
            win=nw[p:p+L]
            hit=[ (j) for j,x in enumerate(tk) if any(sim(x,y)>=0.8 for y in win)]
            sc=len(hit)/len(tk)
            # primo token del testo presente vicino all'inizio della finestra: penalizza finestre che iniziano tardi
            first=min([k for k,y in enumerate(win) if any(sim(x,y)>=0.8 for x in tk)] or [99])
            if first>3: continue
            if sc>best[0]+1e-9: best=(sc,p)
            if sc>=0.85: break
            if p-p0>len(nw): break
        if best[0]>=soglia:
            res.append((times[best[1]],best[0])); p0=best[1]+1
        else: res.append(None)
    return res

def segmenti_tema(T):
    """segmenti di trascrizione del tema, con tempo pulito"""
    out=[]; off=0.0
    for vid,s,e in T['pezzi']:
        segs=TR[vid]
        a=min(segs,key=lambda x:abs(x['inizio']-s))['inizio']; b=min(segs,key=lambda x:abs(x['fine']-e))['fine']
        a_cut=max(0,a-0.12); b_cut=b+0.30; ca=F[vid](a_cut); cb=F[vid](b_cut)
        for sg in segs:
            if a_cut<=sg['inizio']<=b_cut:
                ws=[]; 
                for t,p in sg['parole']:
                    if p.startswith(' ') or not ws: ws.append([F[vid](t)-ca+off,p.strip()])
                    else: ws[-1][1]+=p
                ws=[w for w in ws if norm(w[1])]
                out.append(dict(t=F[vid](sg['inizio'])-ca+off, testo=sg['testo'], parole=ws))
        off+=cb-ca
    return out,off
def dp_allinea(testi, segs):
    import math
    n=len(testi); m=len(segs)
    toks=[tokens(x) for x in testi]
    segn=[[norm(w) for _,w in s['parole']] for s in segs]
    def score(i,j):
        tk=toks[i]
        if not tk: return 0.0,None
        win=segn[j]+(segn[j+1] if j+1<m else [])
        hit=[x for x in tk if any(sim(x,y)>=0.8 for y in win)]
        return len(hit)/len(tk), None
    S=[[score(i,j)[0] for j in range(m)] for i in range(n)]
    NEG=-1e9; dp=[[NEG]*m for _ in range(n)]; bk=[[0]*m for _ in range(n)]
    for i in range(n):
        for j in range(m):
            prior=-0.15*abs(j-(i+0.5)*m/n)/m
            if i==0: dp[i][j]=S[i][j]+prior; continue
            bj=max(range(j+1),key=lambda q:dp[i-1][q]); dp[i][j]=dp[i-1][bj]+S[i][j]+prior; bk[i][j]=bj
    j=max(range(m),key=lambda q:dp[n-1][q]); pos=[0]*n
    for i in range(n-1,-1,-1):
        pos[i]=j; j=bk[i][j]
    res=[]
    for i in range(n):
        j=pos[i]; tk=toks[i]; s=S[i][j]; t=segs[j]['t']
        if s>=0.3 and tk:
            win=[(tt,w) for sg in segs[j:j+2] for tt,w in sg['parole']]
            for tt,w in win:
                if any(sim(norm(w),x)>=0.8 for x in tk if len(x)>=4): t=min(t if False else 1e9,tt) if False else tt; break
        res.append([t,s])
    # interpola le schede con punteggio basso, rendi monotono
    good=[i for i in range(n) if res[i][1]>=0.3]
    for i in range(n):
        if res[i][1]<0.3:
            a=max([g for g in good if g<i],default=None); b=min([g for g in good if g>i],default=None)
            if a is not None and b is not None: res[i][0]=res[a][0]+(res[b][0]-res[a][0])*(i-a)/(b-a)
            elif a is not None: res[i][0]=res[a][0]+3*(i-a)
            elif b is not None: res[i][0]=max(0,res[b][0]-3*(b-i))
    for i in range(1,n): res[i][0]=max(res[i][0],res[i-1][0]+0.5)
    return res
