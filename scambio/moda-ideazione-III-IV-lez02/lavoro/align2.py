import json,re,unicodedata,numpy as np
def norm(w):
    w=unicodedata.normalize('NFKD',w.lower()); w=''.join(c for c in w if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9]','',w)
seg=json.load(open('trasc.json'))
TW=[]
for s in seg:
    cur=None
    for t,pc in s['parole']:
        if pc.startswith(' ') or cur is None:
            if cur: TW.append(cur)
            cur=[t,pc.strip()]
        else: cur[1]+=pc
    if cur: TW.append(cur)
TW=[(t,norm(w)) for t,w in TW if norm(w)]
P=len(TW); ts=np.array([t for t,_ in TW]); st=np.array([w[:4] if len(w)>=4 else w for _,w in TW])
units=json.load(open('units.json'))
NT=12; W=3
K=np.ones(2*W+1)
S=np.full((len(units),P),0.0)
cache={}
for u,un in enumerate(units):
    toks=[norm(w) for w in un['t'].split() if norm(w)][:NT]
    for k,tk in enumerate(toks):
        s=tk[:4] if len(tk)>=4 else tk
        if s not in cache: cache[s]=(st==s).astype(float)
        e=np.convolve(cache[s],K,'same')>0   # e[i]: stem in TW[i-W..i+W]
        # token k expected at j+k
        sh=np.zeros(P); 
        if k<P: sh[:P-k]=e[k:]
        wgt=1.0 if len(tk)>=4 else 0.4
        S[u]+=sh*wgt*(1.5 if k<4 else 1.0)
# viterbi monotone
U=len(units); NEG=-1e9
best=np.zeros((U,P)); arg=np.zeros((U,P),int)
prev=S[0].copy(); best[0]=prev
for u in range(1,U):
    pm=np.maximum.accumulate(best[u-1]); pa=np.zeros(P,int)
    # argmax prefix
    cur=0;ca=0
    run=-1e18;ra=0
    for j in range(P):
        if best[u-1][j]>run: run=best[u-1][j]; ra=j
        pa[j]=ra
    # strictly increasing: use prefix up to j-1
    shifted=np.empty(P); shifted[0]=NEG; shifted[1:]=pm[:-1]
    sa=np.empty(P,int); sa[0]=0; sa[1:]=pa[:-1]
    best[u]=S[u]+shifted; arg[u]=sa
j=int(np.argmax(best[-1])); path=[j]
for u in range(U-1,0,-1):
    j=int(arg[u][j]); path.append(j)
path=path[::-1]
res=[]
for u,un in enumerate(units):
    j=path[u]; sc=S[u][j]
    res.append({'i':u,'p':un['p'],'k':un['k'],'t':un['t'],'t0':float(ts[j]),'score':round(float(sc),1),'j':j})
json.dump(res,open('align.json','w'),ensure_ascii=False)
for r in res: print(r['i'],round(r['t0']),r['score'],r['t'][:60])
