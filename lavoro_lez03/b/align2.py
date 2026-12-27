import json,re,unicodedata
W='/home/user/work/'
def norm(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9]','',w)
A=json.load(open(W+'b/align.json')); words=A['words']; sents=json.load(open(W+'b/sents.json'))
segs=json.load(open(W+'trasc.json'))
def toks(s): return [norm(x)[:6] for x in s.split() if len(norm(x))>3]
# trascrizione: finestre di 2 segmenti consecutivi
S=[set(toks(s['testo'])) for s in segs]
P=[toks(t) for _,t in sents]; Pset=[set(p) for p in P]
n,m=len(segs),len(sents)
def sim(i,k):  # segmento i (+i+1) vs frase k
    a=S[i]|(S[i+1] if i+1<n else set()); b=Pset[k]
    if len(b)<3: return 0
    return len(a&b)/len(b)
NEG=-1e9
# DP monotono: ogni frase k assegnata a un segmento i crescente (o saltata con costo)
import numpy as np
sc=np.array([[sim(i,k) for i in range(n)] for k in range(m)])
thr=0.45
dp=np.full((m+1,n+1),0.0); bt={}
for k in range(1,m+1):
    for i in range(1,n+1):
        best=dp[k][i-1]; mv=('i',)
        v=dp[k-1][i]; 
        if v>best: best=v; mv=('k',)
        s=sc[k-1][i-1]
        if s>=thr:
            v=dp[k-1][i-1]+s
            if v>best: best=v; mv=('m',)
        dp[k][i]=best; bt[(k,i)]=mv
k,i=m,n; ass={}
while k>0 and i>0:
    mv=bt[(k,i)]
    if mv[0]=='m': ass[k-1]=i-1; k-=1; i-=1
    elif mv[0]=='k': k-=1
    else: i-=1
out=[]
for k,(pg,t) in enumerate(sents):
    i=ass.get(k)
    out.append({'pg':pg,'txt':t,'seg':i,'t':None if i is None else round(segs[i]['inizio'],2),'sim':None if i is None else round(float(sc[k][i]),2)})
json.dump(out,open(W+'b/align2.json','w'),ensure_ascii=False)
print(len(out),'allineate',sum(1 for o in out if o['seg'] is not None))
for o in out:
    if o['pg'] in (5,6,7,13,14,20,26): print(o['pg'],o['t'],o['sim'],o['txt'][:60])
