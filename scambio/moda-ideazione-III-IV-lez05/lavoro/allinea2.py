import json,re,unicodedata
segs=json.load(open('/home/user/w/trasc.json'))
fr=json.load(open('/home/user/w/pr/frasi.json'))
def norm(w):
    w=unicodedata.normalize('NFD',w.lower());w=''.join(c for c in w if unicodedata.category(c)!='Mn')
    return re.sub(r'[^a-z0-9]','',w)
STOP=set('di a da in con su per tra fra il lo la i gli le un uno una e ed o che si non ma del della dei delle dello al alla ai alle nel nella nei nelle sul sulla come anche era erano ha hanno'.split())
S=[[norm(w) for w in s['testo'].split() if norm(w)] for s in segs]
F=[[norm(w) for w in f.split() if norm(w)] for f in fr]
def sim(a,b):
    return a==b or (len(a)>=5 and len(b)>=5 and a[:5]==b[:5])
import math
nS=len(S); R=[]
def score(i,j):
    f=F[i]; need=max(3,int(len(f)*1.15)); w=[];k=j
    while k<nS and len(w)<need: w+=S[k];k+=1
    keyf=[x for x in f if x not in STOP] or f
    pool=list(w); hit=0
    for x in keyf:
        for q,y in enumerate(pool):
            if sim(x,y): hit+=1; pool.pop(q); break
    # precision term: first segment words must overlap
    first=sum(1 for y in S[j] if any(sim(y,x) for x in f))/max(1,len(S[j]))
    return hit/len(keyf)+0.3*first, k
NEG=-1e9
n=len(F)
best=[[NEG]*nS for _ in range(n)]; back=[[0]*nS for _ in range(n)]; SC={}
for i in range(n):
    for j in range(nS):
        s,_=score(i,j); SC[i,j]=s
for j in range(nS): best[0][j]=SC[0,j]
for i in range(1,n):
    pm=NEG;pj=0
    for j in range(nS):
        # best of previous with start < j  (strictly)
        if j>0 and best[i-1][j-1]>pm: pm=best[i-1][j-1]; pj=j-1
        best[i][j]=pm+SC[i,j] if pm>NEG else NEG; back[i][j]=pj
j=max(range(nS),key=lambda j:best[n-1][j]); path=[j]
for i in range(n-1,0,-1): j=back[i][j]; path.append(j)
path=path[::-1]
res=[]
for i,j in enumerate(path):
    res.append({'i':i,'testo':fr[i],'seg':j,'t0':segs[j]['inizio'],'score':round(SC[i,j],2)})
json.dump(res,open('/home/user/w/pr/allineate.json','w'),ensure_ascii=False)
low=[r for r in res if r['score']<0.6]
print('basso',len(low),[ (r['i'],r['score']) for r in low])
for i in (3,20,45,70,100,130,160,190):print(i,round(res[i]['t0'],1),fr[i][:50],'|',segs[res[i]['seg']]['testo'][:50])
