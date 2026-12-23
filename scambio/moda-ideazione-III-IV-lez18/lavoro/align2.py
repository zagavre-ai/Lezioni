import json,re,unicodedata,math,collections
L='/tmp/claude-0/s/859877325679/scratchpad/lez/'
exec(open('align.py').read().split("asr=json.load")[0])   # sents, norm
asr=json.load(open(L+'trasc.json'))
STOP=set('che di la il le lo gli un una uno per con del della dei delle degli dal dalla nel nella in e a da su al alla ai alle come ma o si non sono e è era viene vengono sia anche più molto questo questa questi queste quello quella ovvero cioè diciamo quindi infatti poi mentre suo sua suoi sue loro essere ha hanno'.split())
def stems(t):
    out=[]
    for w in re.findall(r"[A-Za-zÀ-ÿ0-9]+",t):
        n=norm(w)
        if len(n)>=4 and n not in STOP: out.append(n[:6])
    return out
S=[set(stems(x['testo'])) for x in asr]
P=[stems(s) for s in sents]
df=collections.Counter()
for s in S: 
    for w in s: df[w]+=1
for p in P:
    for w in set(p): df[w]+=0
N=len(S)
def idf(w): return math.log((N+1)/(df[w]+1))+0.3
def score(i,j):
    p=P[i]
    if not p: return 0
    win=S[j]|(S[j+1] if j+1<N else set())|(S[j+2] if j+2<N else set())
    tot=sum(idf(w) for w in p); hit=sum(idf(w) for w in p if w in win)
    return hit/tot
NP=len(P)
SK=0.12 # soglia: sotto non si lega
# DP: best[i][j]=max score assigning sentences up to i, sentence i at j (or skipped -> carry j)
import numpy as np
sc=np.array([[score(i,j) for j in range(N)] for i in range(NP)])
best=np.full((NP+1,N+1),-1e9); best[0,:]=0
arg=np.zeros((NP+1,N+1),dtype=int); take=np.zeros((NP+1,N+1),dtype=bool)
# state f[i][j]: sentences < i processed, next allowed segment >= j
f=np.zeros((NP+1,N+2)); ch=np.zeros((NP+1,N+2),dtype=int)
for i in range(NP-1,-1,-1):
    for j in range(N,-1,-1):
        # opzione skip frase i
        v=f[i+1,j]; c=-1
        # opzione assegnare a k>=j
        for k in range(j,min(N,j+400)):
            s=sc[i,k]-SK
            if s>0:
                val=s+f[i+1,k+1]
                if val>v: v=val;c=k
        f[i,j]=v; ch[i,j]=c
j=0;assign={}
for i in range(NP):
    c=ch[i,j]
    if c>=0: assign[i]=c; j=c+1
def segscore(i,k):
    p=P[i]
    if not p or k<0 or k>=N: return 0
    return sum(idf(w) for w in set(p) if w in S[k])
prev=-1
for i,k in sorted(assign.items()):
    cand=[c for c in (k-1,k,k+1,k+2) if 0<=c<N]
    best=max(segscore(i,c) for c in cand)
    for c in cand:
        if c>=prev and segscore(i,c)>=max(best*0.8,1.5): assign[i]=c; break
    prev=assign[i]
out=[]
for i,s in enumerate(sents):
    k=assign.get(i)
    out.append({'i':i,'testo':s,'seg':int(k) if k is not None else None,'t0':asr[k]['inizio'] if k is not None else None,'sc':round(float(sc[i,k]),2) if k is not None else 0})
json.dump(out,open('sents.json','w'),ensure_ascii=False)
for o in out: print(o['i'],o['seg'],o['t0'] and round(o['t0']),o['sc'],o['testo'][:70])
