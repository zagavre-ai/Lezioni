import json,re,unicodedata
S=json.load(open('../tr/trasc.json')); U=json.load(open('units.json')); T0=json.load(open('Tsnap.json'))
def norm(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if unicodedata.category(c)!='Mn'); return re.sub(r'[^a-z0-9]','',w)
STOP=set('il lo la le i gli un una di a da in con su per tra fra e ed o che del dello della dei degli delle al allo alla ai agli alle dal dalla nel nella nei nelle sul sulla non si ha ma poi anche come quando quindi questo questa sono essere viene vanno'.split())
def keys(t): return set(norm(w)[:5] for w in t.split() if len(norm(w))>2 and norm(w) not in STOP)
UK=[keys(u) for u in U]; SK=[keys(s['testo']) for s in S]
def prec(j,u):
    k=SK[j]
    return (len(k&UK[u])/len(k)) if k else 0
segst=[s['inizio'] for s in S]
T=list(T0)
for u in range(len(U)):
    j=min(range(len(S)),key=lambda i:abs(segst[i]-T0[u]))
    lo=T[u-1]+0.3 if u>0 else 0
    while j>0 and segst[j-1]>=lo and prec(j-1,u)>=0.34 and prec(j-1,u)>prec(j-1,u-1 if u>0 else u)+0.0 and len(S[j-1]['testo'].split())>=3:
        j-=1
    # if segment j low precision but j+1 high, move forward
    while j<len(S)-1 and prec(j,u)<0.2 and prec(j+1,u)>=0.4 and segst[j+1]<T0[u]+8: j+=1
    T[u]=segst[j]
for i in range(1,len(T)):
    if T[i]<=T[i-1]: T[i]=T[i-1]+0.05
ch=[(u,T0[u],T[u]) for u in range(len(U)) if abs(T[u]-T0[u])>0.5]
print(len(ch)); 
for c in ch[:60]: print(c, U[c[0]][:50])
json.dump(T,open('Tsnap2.json','w'))
