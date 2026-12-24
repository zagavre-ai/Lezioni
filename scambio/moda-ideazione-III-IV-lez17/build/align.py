# -*- coding: utf-8 -*-
import json,re,difflib,unicodedata
from units import units
def norm(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9]','',w)
T=json.load(open('/work/lez17/trascr.json'))
def parole():
    out=[]
    for s in T:
        cur=None
        for t,w in s['parole']:
            if w.startswith(' ') or cur is None:
                if cur: out.append(cur)
                cur=[t,w.strip(),t]
            else:
                cur[1]+=w
            cur[2]=t
        if cur: out.append(cur)
    return out
WW=parole()
W=[(a,norm(w)) for a,w,b in WW]
W=[(t,w) for t,w in W if w]
def sim(a,b):
    if a==b: return 1.0
    return difflib.SequenceMatcher(None,a,b).ratio()
def start_of(utoks,j,span=150):
    best=(-1,j)
    n=min(7,len(utoks))
    for k in range(j,min(len(W)-1,j+span)):
        sc=0
        # allinea i primi n token con scorrimento locale
        q=k
        for u in utoks[:n]:
            m=0;bm=None
            for d in range(0,3):
                if q+d<len(W):
                    r=sim(u,W[q+d][1])
                    if r>m: m=r;bm=d
            if m>0.75: sc+=m; q+=bm+1
            else: q+=1
        sc/=n
        if sc>best[0]+1e-9: best=(sc,k)
        if sc>=0.97: break
    return best
def align():
    U=units(); j=0; res=[]
    for u in U:
        toks=[norm(x) for x in u['text'].split()]; toks=[t for t in toks if t]
        sc,k=start_of(toks,j)
        if sc<0.55: k=min(j,len(W)-1)
        u['t0']=W[k][0]; u['score']=round(sc,2); u['k']=k
        res.append(u); j=min(k+max(2,len(toks)//2),len(W)-2)
    return res
if __name__=='__main__':
    R=align()
    for u in R: print('%7.1f %.2f s%-2d %s'%(u['t0'],u['score'],u['slide'],u['text'][:60]))
