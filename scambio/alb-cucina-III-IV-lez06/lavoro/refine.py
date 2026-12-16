import json,re,math,unicodedata,numpy as np
C=json.load(open('cards_t.json'));WW=json.load(open('words.json'))
def norm(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if not unicodedata.combining(c)); return re.sub(r"[^a-z0-9]","",w)[:5]
Wn=[norm(w) for t,w,_ in WW]; Wt=[t for t,w,_ in WW]
STOP=set('di a da in con su per tra fra il lo la le gli i un una e che del dell della delle dei degli al alla alle ai nel nell nella nelle sono come o ma si non pi'.split())
from collections import Counter
df=Counter()
for c in C:
    for t in set(norm(x) for x in re.findall(r"[\w']+",c['txt'])): df[t]+=1
idf=lambda t:math.log(1+len(C)/(1+df[t]))
def cov(c,p):
    toks=[norm(x) for x in re.findall(r"[\w']+",c['txt'])]; ts=[t for t in set(toks) if t and t not in STOP]
    L=max(8,int(len(toks)*1.3)); win=set(Wn[p:p+L]); tot=sum(idf(t) for t in ts) or 1
    first=[norm(x) for x in re.findall(r"[\w']+",c['txt'])[:3]]
    bonus=sum(0.15 for k,t in enumerate(first) if p+k<len(Wn) and Wn[p+k]==t and t not in STOP)
    return sum(idf(t) for t in ts if t in win)/tot+bonus
import bisect
n=len(C);i=0;fixed=0
while i<n:
    if C[i]['anc']: i+=1;continue
    j=i
    while j<n and not C[j]['anc']: j+=1
    lo=bisect.bisect_left(Wt,C[i-1]['t0i']+1.0) if i>0 else 0
    hi=bisect.bisect_left(Wt,C[j]['t0i']) if j<n else len(Wt)-1
    cur=lo
    for k in range(i,j):
        best=(0,None)
        for p in range(cur,max(cur+1,hi-2)):
            s=cov(C[k],p)-0.0004*(p-cur)
            if s>best[0]: best=(s,p)
        if best[1] is not None and best[0]>=0.3:
            C[k]['t0i']=round(Wt[best[1]],2);C[k]['cov']=round(best[0],2);C[k]['anc']=True;cur=best[1]+3;fixed+=1
        else:
            # interpolazione sul resto
            pass
    i=j
# interpolazione finale per le non ancorate
T=[c['t0i'] for c in C]
i=0
while i<n:
    if C[i]['anc']: i+=1;continue
    j=i
    while j<n and not C[j]['anc']: j+=1
    ta=T[i-1] if i>0 else 0; tb=T[j] if j<n else WW[-1][0]
    w=[len(C[k]['txt']) for k in range(i,j)];tot=sum(w);acc=0
    for k in range(i,j): T[k]=ta+(tb-ta)*(acc+0.5*w[k-i])/(tot+1);acc+=w[k-i]
    i=j
for c,t in zip(C,T): c['t0i']=round(t,2)
bad=sum(1 for c in C if not c['anc']);print('recuperate',fixed,'ancora interpolate',bad)
# ordine monotono
for k in range(1,n):
    if C[k]['t0i']<C[k-1]['t0i']+0.5: C[k]['t0i']=round(C[k-1]['t0i']+0.5,2)
json.dump(C,open('cards_t.json','w'),ensure_ascii=False,indent=0)
