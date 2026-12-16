import json,re,unicodedata,math,numpy as np
S=json.load(open('../w/trasc.json')); C=json.load(open('cards.json'))
def norm(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]","",w)[:5]
WW=json.load(open('words.json')); W=[(t,norm(w)) for t,w,_ in WW]
N=len(W); Wn=[x[1] for x in W]
STOP=set('di a da in con su per tra fra il lo la le gli i un una e che del dell della delle dei degli al alla alle ai nel nell nella nelle sono come o ma si non pi'.split())
from collections import Counter
df=Counter()
for c in C:
    for t in set(norm(x) for x in re.findall(r"[\w']+",c['txt'])): df[t]+=1
def idf(t): return math.log(1+len(C)/(1+df[t]))
cum={}
def occ(t):
    if t not in cum:
        a=np.array([1 if x==t else 0 for x in Wn]);cum[t]=np.concatenate([[0],np.cumsum(a)])
    return cum[t]
NEG=-1e9
dp=[];arg=[]
prev=None
Ls=[]
for i,c in enumerate(C):
    toks=[norm(x) for x in re.findall(r"[\w']+",c['txt'])]
    L=max(8,int(len(toks)*1.3)); Ls.append(L)
    ts=[t for t in set(toks) if t and t not in STOP]
    sc=np.zeros(N)
    for t in ts:
        o=occ(t); p=np.arange(N); e=np.minimum(p+L,N)
        sc+= idf(t)*((o[e]-o[p])>0)
    # bonus prime parole al punto di inizio
    first=[norm(x) for x in re.findall(r"[\w']+",c['txt'])[:3]]
    for k,t in enumerate(first):
        if t and t not in STOP:
            a=np.array([1.0 if (p+k<N and Wn[p+k]==t) else 0 for p in range(N)]); sc+=0.6*idf(t)*a
    if prev is None: cur=sc; a_=np.zeros(N,int)
    else:
        pm=np.maximum.accumulate(prev); pa=np.zeros(N,int); best=0
        pidx=np.zeros(N,int); bi=0
        for p in range(N):
            if prev[p]>=prev[bi]: bi=p
            pidx[p]=bi
        sh=3   # distanza minima in parole
        cur=np.full(N,NEG); a_=np.zeros(N,int)
        cur[sh:]=sc[sh:]+prev[pidx[:N-sh]]; a_[sh:]=pidx[:N-sh]
    dp.append(cur);arg.append(a_);prev=cur
p=int(np.argmax(prev));pos=[0]*len(C)
for i in range(len(C)-1,-1,-1):
    pos[i]=p; p=int(arg[i][p])
for i,c in enumerate(C):
    c['wi']=pos[i]; c['t0']=W[pos[i]][0]
json.dump(C,open('cards_t.json','w'),ensure_ascii=False,indent=0)
for c in C[::5]: print(c['id'],round(c['t0']/60,2),c['txt'][:55])
# copertura e interpolazione delle card non ancorate
cov=[]
for i,c in enumerate(C):
    toks=[norm(x) for x in re.findall(r"[\w']+",c['txt'])]
    ts=[t for t in set(toks) if t and t not in STOP]
    p=c['wi'];L=Ls[i];win=set(Wn[p:p+L])
    tot=sum(idf(t) for t in ts) or 1; m=sum(idf(t) for t in ts if t in win)
    c['cov']=round(m/tot,2)
anch=[c['cov']>=0.45 for c in C]
T=[c['t0'] for c in C]
i=0
while i<len(C):
    if anch[i]: i+=1; continue
    j=i
    while j<len(C) and not anch[j]: j+=1
    t_a=T[i-1] if i>0 else 0; t_b=T[j] if j<len(C) else S[-1]['fine']
    w=[len(C[k]['txt']) for k in range(i,j)]; tot=sum(w); acc=0
    for k in range(i,j):
        T[k]=t_a+(t_b-t_a)*(acc/(tot+ (len(C[i-1]['txt']) if i>0 else 0)*0.0+1))*1.0 if False else t_a+ (t_b-t_a)*((acc+ (len(C[i-1]['txt'])*0.8 if i>0 else 0))/(tot+(len(C[i-1]['txt'])*0.8 if i>0 else 0)+1e-9))
        acc+=len(C[k]['txt'])
    i=j
for c,t in zip(C,T): c['t0i']=round(t,2); c['anc']=c['cov']>=0.45
json.dump(C,open('cards_t.json','w'),ensure_ascii=False,indent=0)
print('ancorate',sum(anch),'su',len(C))
bad=[(C[i]['id'],C[i]['t0i'],C[i-1]['t0i']) for i in range(1,len(C)) if C[i]['t0i']-C[i-1]['t0i']<2.0]
print(len(bad),bad[:15])
