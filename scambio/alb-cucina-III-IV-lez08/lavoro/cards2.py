import json,re,unicodedata
cards=json.load(open('cards_raw.json')); S=json.load(open('/tmp/claude-0/s/954063192707/scratchpad/lez8/trasc.json'))
def stems(t):
    t=unicodedata.normalize('NFD',t.lower()); t=''.join(c for c in t if unicodedata.category(c)!='Mn')
    return set(w[:5] for w in re.findall(r'[a-z0-9]+',t) if len(w)>=4)
CS=[stems(c['text']) for c in cards]; SS=[stems(s['testo']) for s in S]
N=len(cards);M=len(S);W=45
NEG=-1e9
ANC={"Nell'antichità":227,"Il menu è il documento":233,"Le imprese di ristorazione si affidano":238,"Molte persone devono escludere":304,"Per una corretta strategia":316,"Un cliente consulta":329,"Gli studi di marketing evidenziano":356,"La redazione finale":367,"Il primo punto di ogni piano":81,"Il tipo di clientela":92,"Ogni tipologia di clientela":137}
anc={}
for i,c in enumerate(cards):
    for k,v in ANC.items():
        if c['text'].startswith(k) and v not in anc.values(): anc[i]=v
# dp[i][j]: best score assigning cards[0..i-1], with card i starting at seg j
def sc(i,j,e):
    w=set().union(*SS[j:e]) if e>j else set()
    c=CS[i]
    if not c or not w: return 0
    inter=len(c&w); return 2*inter/(len(c)+len(w))
import functools
sc=functools.lru_cache(None)(sc)
dp=[[NEG]*(M+1) for _ in range(N+1)]; bp=[[0]*(M+1) for _ in range(N+1)]
# card 0 starts at seg>=0 (<=10): intro excluded
for j in range(0,12): dp[0][j]=0
print(anc)
for i in range(N):
    for j in range(M):
        if dp[i][j]<=NEG/2: continue
        if i in anc and j!=anc[i]: continue
        for e in range(j,min(M,j+W)+1):
            v=dp[i][j]+(sc(i,j,e) if e>j else -0.05)
            if v>dp[i+1][e]: dp[i+1][e]=v; bp[i+1][e]=j
best=max(range(M+1),key=lambda e:dp[N][e]); 
st=[0]*N; e=best
for i in range(N,0,-1):
    j=bp[i][e]; st[i-1]=j; e=j
out=[]
for i,c in enumerate(cards):
    c['seg']=st[i]; c['t']=S[st[i]]['inizio']; out.append(c)
for i in range(N): out[i]['end_seg']=st[i+1] if i+1<N else best
json.dump(out,open('cards_al.json','w'),ensure_ascii=False)

