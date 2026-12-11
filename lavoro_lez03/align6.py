import json,re,unicodedata,numpy as np
S=json.load(open('../tr/trasc.json')); U=json.load(open('units.json'))
def norm(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if unicodedata.category(c)!='Mn'); return re.sub(r'[^a-z0-9]','',w)
STOP=set('il lo la le i gli un una di a da in con su per tra fra e ed o che del dello della dei degli delle al allo alla ai agli alle dal dalla nel nella nei nelle sul sulla non si ha ma poi anche come quando quindi questo questa sono essere viene vanno diciamo praticamente innanzitutto infatti perche cioe pero'.split())
def keys(t): return [norm(w)[:5] for w in t.split() if len(norm(w))>2 and norm(w) not in STOP]
UK=[set(keys(u)) for u in U]
nS=len(S); nU=len(U)
sc=np.zeros((nS,nU))
for j,s in enumerate(S):
    k=keys(s['testo'])
    if len(k)<2: continue
    for u in range(nU):
        hit=sum(1 for x in k if x in UK[u])
        p=hit/len(k)
        # unit coverage bonus small
        sc[j,u]=p-0.30 if hit>=2 else -0.5
# DP monotone
NEG=-1e9
f=np.zeros((nS+1,nU)); bk=np.zeros((nS+1,nU),dtype=np.int32)  # bk: -1 skip, else prev unit
for j in range(1,nS+1):
    # best prefix max of f[j-1][:u+1]
    pm=np.maximum.accumulate(f[j-1]); pa=np.zeros(nU,dtype=np.int32)
    # argmax prefix
    am=np.zeros(nU,dtype=np.int32); b=0
    for u in range(nU):
        if f[j-1][u]>=f[j-1][b]: b=u
        am[u]=b
    take=pm+sc[j-1]
    skip=f[j-1]
    use=take>skip
    f[j]=np.where(use,take,skip)
    bk[j]=np.where(use,am,-1)
# traceback
u=int(np.argmax(f[nS])); j=nS; assign=[None]*nS
while j>0:
    if bk[j][u]>=0 and f[j][u]==f[j-1][bk[j][u]]+sc[j-1][u] if False else bk[j][u]>=0:
        assign[j-1]=u; u=int(bk[j][u])
    j-=1
first={}; 
for j,a in enumerate(assign):
    if a is not None and a not in first: first[a]=j
T=[None]*nU
for a,j in first.items(): T[a]=S[j]['inizio']
# interpolate missing
for u in range(nU):
    if T[u] is None:
        p=max([i for i in range(u) if T[i] is not None],default=None)
        q=min([i for i in range(u+1,nU) if T[i] is not None],default=None)
        a=T[p] if p is not None else 0; b=T[q] if q is not None else a+10
        run=[i for i in range(p+1 if p is not None else 0,q if q is not None else nU) if T[i] is None]
        T[u]=a+(b-a)*(run.index(u)+1)/(len(run)+1)
json.dump(T,open('Tseg.json','w'))
T5=json.load(open('Tcard.json')); T0=json.load(open('Tsnap.json'))
for u in range(nU):
    print(u,'%.1f'%T[u],'| old %.1f / dp %.1f'%(T0[u],T5[u]),'' if u in first else '[interp]',U[u][:45])
