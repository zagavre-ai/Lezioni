import json,re,unicodedata
segs=json.load(open('/work/trasc.json')); S=json.load(open('sents.json'))
def tok(t):
    t=unicodedata.normalize('NFD',t.lower()); t=''.join(c for c in t if unicodedata.category(c)!='Mn')
    return [w[:5] for w in re.findall(r'[a-z0-9]+',t) if len(w)>3]
st=[set(tok(s['text'])) for s in S]
sg=[tok(x['testo']) for x in segs]
n=len(segs)
def score(i,j,k):  # sentence i vs segs j..j+k
    w=set(); 
    for q in range(j,min(n,j+k)): w|=set(sg[q])
    a=st[i]
    if not a: return 0
    return len(a&w)/ (len(a)**0.5 * max(1,len(w))**0.5)
# DP: f[i][j] best total with sentence i starting at seg j, nondecreasing j
import math
NEG=-1e9
f=[[NEG]*n for _ in S]; bk=[[0]*n for _ in S]
for i in range(len(S)):
    for j in range(n):
        s=max(score(i,j,k) for k in (1,2,3,4))
        if i==0: f[i][j]=s
        else:
            best=NEG;bj=0
            for jj in range(0,j+1):
                if f[i-1][jj]>best: best=f[i-1][jj];bj=jj
            f[i][j]=best+s-0.02*abs(j-bj-1)*0; bk[i][j]=bj
j=max(range(n),key=lambda j:f[-1][j]); res=[j]
for i in range(len(S)-1,0,-1): j=bk[i][j]; res.append(j)
res=res[::-1]
for i,j in enumerate(res):
    S[i]['seg']=j; S[i]['t']=segs[j]['inizio']
    print(i,j,'%.1f'%segs[j]['inizio'],'%.2f'%max(score(i,j,k) for k in (1,2,3,4)),S[i]['text'][:55],'||',segs[j]['testo'][:50])
json.dump(S,open('sents_t.json','w'),ensure_ascii=False)
