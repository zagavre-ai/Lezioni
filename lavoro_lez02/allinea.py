import json,re,unicodedata
fr=json.load(open('frasi_pdf.json'))
T=json.load(open('trasc.json')); S=T if isinstance(T,list) else T['segmenti']
W=[]  # (t,parola,seg)
for si,s in enumerate(S):
    for t,w in s['parole']: W.append((t,w,si))
def norm(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if c.isalnum())
    return w
def key(w):
    return norm(w)[:5]
Wk=[key(w) for _,w,_ in W]
# frasi pulite
fr[2]="Ogni tessuto possiede delle particolari proprietà estetiche, diverse origini, reazioni chimiche o proprietà tecniche."
fr[0]=fr[1]=None
ids=[i for i,f in enumerate(fr) if f]
import numpy as np
N=len(W)
def kws(f):
    ws=[key(x) for x in f.split() if len(norm(x))>=4]
    return ws
sc={}
prefix={}
for i in ids:
    ks=kws(fr[i]); n=len(fr[i].split()); win=int(n*1.3)+6
    arr=np.zeros(N)
    kset=set(ks)
    for s in range(N):
        seen=set(Wk[s:s+win])&kset
        arr[s]=len(seen)/max(1,len(kset))
    sc[i]=(arr,n)
# DP
best=np.full((len(ids),N),-1e9); arg=np.zeros((len(ids),N),int)
for a,i in enumerate(ids):
    arr,n=sc[i]
    if a==0: best[0]=arr; continue
    pn=sc[ids[a-1]][1]; gap=max(2,int(pn*0.35))
    pb=best[a-1]
    run=np.maximum.accumulate(pb); ra=np.zeros(N,int)
    # argmax cumulative
    cur=0
    for s in range(N):
        if pb[s]>=pb[cur]: cur=s
        ra[s]=cur
    for s in range(N):
        p=s-gap
        if p<0: best[a][s]=-1e9; continue
        best[a][s]=run[p]+arr[s]; arg[a][s]=ra[p]
s=int(np.argmax(best[-1])); path=[s]
for a in range(len(ids)-1,0,-1):
    s=arg[a][s]; path.append(s)
path=path[::-1]
out=[]
for a,i in enumerate(ids):
    s=path[a]; out.append({'i':i,'t':W[s][0],'sc':round(float(sc[i][0][s]),2),'testo':fr[i]})
json.dump(out,open('allineate.json','w'),ensure_ascii=False,indent=1)
for o in out: print(o['i'],'%.1f'%o['t'],o['sc'],o['testo'][:60])
