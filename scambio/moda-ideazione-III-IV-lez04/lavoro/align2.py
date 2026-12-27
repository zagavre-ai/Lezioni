import re,json,math,collections
sents=json.load(open('sents.json'))
tr=json.load(open('/tmp/lez/w/trasc.json'))
STOP=set('di a da in con su per tra fra il lo la i gli le un uno una e ed o ma che chi cui non si è sono come anche del dello della dei degli delle al allo alla ai agli alle dal dallo dalla dai dagli dalle nel nello nella nei negli nelle sul sullo sulla sui sugli sulle ha hanno viene vengono questo questa questi queste quello quella invece diciamo quindi infatti ovvero più molto stesso stessa quali quale poi'.split())
def stems(t):
    ws=re.findall(r"[a-zàèéìòù0-9]+",t.lower().replace("'"," "))
    return [w[:5] for w in ws if w not in STOP and len(w)>2 or w.isdigit()]
S=[collections.Counter(stems(s)) for s in sents]
G=[collections.Counter(stems(g['testo'])) for g in tr]
df=collections.Counter()
for c in S+G:
    for k in c: df[k]+=1
N=len(S)+len(G)
idf={k:math.log(N/df[k]) for k in df}
def vec(c): return {k:v*idf[k] for k,v in c.items()}
def cos(a,b):
    num=sum(a[k]*b.get(k,0) for k in a)
    da=math.sqrt(sum(v*v for v in a.values())); db=math.sqrt(sum(v*v for v in b.values()))
    return num/(da*db) if da and db else 0
SV=[vec(c) for c in S]
GV=[vec(c) for c in G]
W2=[vec(G[i]+(G[i+1] if i+1<len(G) else collections.Counter())) for i in range(len(G))]
sim=[[max(cos(SV[i],GV[a]),0.85*cos(SV[i],W2[a])) for a in range(len(G))] for i in range(len(S))]
# monotone DP
n=len(S);m=len(G)
dp=[[0]*m for _ in range(n)];bp=[[0]*m for _ in range(n)]
for a in range(m): dp[0][a]=sim[0][a]
for i in range(1,n):
    best=-1;ba=0
    for a in range(m):
        if dp[i-1][a]>best: best=dp[i-1][a];ba=a
        dp[i][a]=sim[i][a]+best-0.0; bp[i][a]=ba
a=max(range(m),key=lambda x:dp[n-1][x]);path=[a]
for i in range(n-1,0,-1):
    a=bp[i][a];path.append(a)
path=path[::-1]
out=[]
for i in range(n):
    out.append({'i':i,'t':sents[i],'seg':path[i],'start':tr[path[i]]['inizio'],'sim':round(sim[i][path[i]],2)})
json.dump(out,open("align2.json","w"),ensure_ascii=False); json.dump(sim,open("sim.json","w"))
for o in out: print(o['i'],o['seg'],round(o['start'],1),o['sim'],o['t'][:50],'||',tr[o['seg']]['testo'][:40])
