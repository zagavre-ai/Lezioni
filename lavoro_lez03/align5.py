import json,re,unicodedata,numpy as np
S=json.load(open('../tr/trasc.json')); U=json.load(open('units.json'))
def norm(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if unicodedata.category(c)!='Mn'); return re.sub(r'[^a-z0-9]','',w)
TW=[]
for si,s in enumerate(S):
    cur=None
    for t,w in s['parole']:
        if w.startswith(' ') or cur is None:
            if cur: TW.append((cur[0],norm(cur[1])))
            cur=[t,w]
        else: cur[1]+=w
    if cur: TW.append((cur[0],norm(cur[1])))
TW=[x for x in TW if x[1]]
tt=np.array([x[0] for x in TW]); tw=[x[1] for x in TW]
PW=[];PU=[]
for ui,u in enumerate(U):
    for w in u.split():
        n=norm(w)
        if n: PW.append(n); PU.append(ui)
nP=len(PW); nT=len(tw)
print(nP,nT)
# transcript word index arrays
from collections import defaultdict
ex=defaultdict(list); pf=defaultdict(list)
for j,w in enumerate(tw):
    ex[w].append(j)
    if len(w)>=6: pf[w[:5]].append(j)
GT=0.02; GP=0.45; MIS=-0.25
D=np.zeros((nP+1,nT+1),np.float32)
D[0,:]=0
for j in range(1,nT+1): D[0,j]=0  # free start in transcript
prevrow=D[0]
for i in range(1,nP+1):
    w=PW[i-1]
    s=np.full(nT,MIS,np.float32)
    val=1.0 if len(w)>=4 else (0.4 if len(w)==3 else 0.1)
    for j in ex.get(w,()): s[j]=val
    if len(w)>=6:
        for j in pf.get(w[:5],()):
            if s[j]<0.7: s[j]=0.7
    V=np.empty(nT+1,np.float32); V[0]=prevrow[0]-GP
    V[1:]=np.maximum(prevrow[:-1]+s, prevrow[1:]-GP)
    # D[j]=max_k<=j V[k]-GT*(j-k)
    idx=np.arange(nT+1,dtype=np.float32)
    A=V+GT*idx
    row=np.maximum.accumulate(A)-GT*idx
    D[i]=row; prevrow=row
# traceback from best end
j=int(np.argmax(D[nP])); i=nP
match=[None]*nP
while i>0 and j>0:
    w=PW[i-1]
    # recompute s
    s=-0.25
    if tw[j-1]==w: s=1.0 if len(w)>=4 else (0.4 if len(w)==3 else 0.1)
    elif len(w)>=6 and len(tw[j-1])>=6 and tw[j-1][:5]==w[:5]: s=0.7
    cur=D[i,j]
    if abs(cur-(D[i-1,j-1]+s))<1e-3: 
        if s>=0.4: match[i-1]=j-1
        i-=1;j-=1
    elif abs(cur-(D[i-1,j]-GP))<1e-3: i-=1
    else: j-=1
# unit start = first matched word among first 8 PDF words of unit (time minus nothing)
starts={}
for ui,u in enumerate(U):
    idx=[k for k in range(nP) if PU[k]==ui]
    st=None
    for off,k in enumerate(idx[:10]):
        if match[k] is not None: st=(tt[match[k]]); break
    ends=None
    for k in idx[::-1]:
        if match[k] is not None: ends=tt[match[k]]; break
    starts[ui]=(st,ends)
json.dump({str(k):v for k,v in starts.items()},open('al5.json','w'),default=float)
miss=[u for u,v in starts.items() if v[0] is None]
print('unmatched start',miss)
prev=0
for u in range(len(U)):
    st=starts[u][0]
    if st is not None and st<prev-1: print('NONMONO',u,st,prev)
    if st is not None: prev=st
