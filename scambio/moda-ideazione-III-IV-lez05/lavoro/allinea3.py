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
SC={}
for i in range(n):
    for j in range(nS):
        SC[i,j]=score(i,j)[0]
SK=0.38
# dp[i][p+1]: after items<i, last used seg p (p=-1 -> index 0)
dp=[[NEG]*(nS+1) for _ in range(n+1)]; bk=[[None]*(nS+1) for _ in range(n+1)]
dp[0][0]=0
for i in range(n):
    # prefix max over p< j  of dp[i][p+1]
    pm=NEG;pa=0
    for jj in range(nS+1):   # jj = p+1 index
        # skip transition
        if dp[i][jj]>NEG and dp[i][jj]+SK>dp[i+1][jj]:
            dp[i+1][jj]=dp[i][jj]+SK; bk[i+1][jj]=(jj,'s')
        # take: item i starts at seg j=jj (needs previous p<j i.e. index<=jj)
        if jj>=1:
            j=jj-1
            # candidates p+1 in [0..jj-1+... ] -> previous index <= j
            pass
    pm=NEG;pa=0
    for j in range(nS):
        if dp[i][j]>pm: pm=dp[i][j];pa=j      # previous index (p+1)=j means p=j-1<j
        if pm>NEG and pm+SC[i,j]>dp[i+1][j+1]:
            dp[i+1][j+1]=pm+SC[i,j]; bk[i+1][j+1]=(pa,'t')
jj=max(range(nS+1),key=lambda x:dp[n][x]); res=[]
for i in range(n,0,-1):
    pa,k=bk[i][jj]
    if k=='t': res.append((i-1,jj-1,SC[i-1,jj-1]))
    jj=pa
res=res[::-1]
out=[{'i':i,'testo':fr[i],'seg':j,'t0':segs[j]['inizio'],'score':round(sc,2)} for i,j,sc in res]
json.dump(out,open('/home/user/w/pr/allineate.json','w'),ensure_ascii=False)
took={r['i'] for r in out}
print('presi',len(out),'saltati',[i for i in range(n) if i not in took])
for r in out[::10]:print(r['i'],round(r['t0']),r['score'],fr[r['i']][:45],'|',segs[r['seg']]['testo'][:45])
