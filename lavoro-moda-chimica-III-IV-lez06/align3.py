import json,re,unicodedata,numpy as np
exec(open('align.py').read().split("nw=[norm")[0])
P=[]  # PDF words with sentence idx
for i,s in enumerate(sents):
    for w in s.split(): P.append((i,w))
pn=[norm(w) for _,w in P]; an=[norm(w[1]) for w in W]
print(len(pn),len(an))
def lcs_sim(a,b):
    if a==b: return 1.0
    if not a or not b: return 0
    if len(a)>=4 and len(b)>=4:
        A={a[i:i+2] for i in range(len(a)-1)};B={b[i:i+2] for i in range(len(b)-1)}
        return len(A&B)/len(A|B)
    return 0
# affine-free NW: match +2 if sim>=.6 (score=sim*2), mismatch -1, gap -0.6 on both
n,m=len(pn),len(an)
G=-0.5
prev=np.zeros(m+1);prev[:]=np.arange(m+1)*0   # free start in ASR gaps (teacher ad-lib costs nothing)
H=np.zeros((n+1,m+1),dtype=np.float32);T=np.zeros((n+1,m+1),dtype=np.int8)
# precompute ASR trigram sets per word
for i in range(1,n+1):
    s=np.array([lcs_sim(pn[i-1],an[j]) for j in range(m)],dtype=np.float32)
    sc=np.where(s>=0.5,2*s,-1.0)
    diag=H[i-1,:-1]+sc
    up=H[i-1,1:]+G  # skip PDF word
    best=np.maximum(diag,up)
    row=np.empty(m+1,dtype=np.float32);row[0]=H[i-1,0]+G
    t=np.zeros(m+1,dtype=np.int8)
    # left (skip ASR word) cost 0 -> running max
    cand=np.concatenate([[row[0]],best])
    # T: 1 diag,2 up
    tt=np.where(diag>=up,1,2).astype(np.int8)
    row[1:]=best; t[1:]=tt; t[0]=2
    # left propagation with cost 0.0 (ASR extras free)
    for j in range(1,m+1):
        if row[j-1]>row[j]: row[j]=row[j-1]; t[j]=3
    H[i]=row;T[i]=t
# traceback
i,j=n,m;match={}
while i>0 and j>0:
    t=T[i,j]
    if t==1:
        if lcs_sim(pn[i-1],an[j-1])>=0.5: match[i-1]=j-1
        i-=1;j-=1
    elif t==2: i-=1
    else: j-=1
first={}
for pi,aj in match.items():
    si=P[pi][0]
    if si not in first or pi<first[si][0]: first[si]=(pi,aj)
out=[]
for si,s in enumerate(sents):
    # count matched words in sentence
    k=sum(1 for pi,(sj,_) in zip(range(len(P)),P) if sj==si and pi in match)
    tot=len(s.split())
    ts=[W[match[pi]][0] for pi in range(len(P)) if P[pi][0]==si and pi in match]
    out.append({'i':si,'s':s,'frac':round(k/tot,2),'t':min(ts) if ts else None,'t1':max(ts) if ts else None})
json.dump(out,open('align3.json','w'),ensure_ascii=False)
good=[o for o in out if o['frac']>=0.4]
print(len(good),'/',len(out),'frasi con >=40% parole trovate')
for o in out[::8]:print(o['i'],o['t'],o['frac'],o['s'][:50])
