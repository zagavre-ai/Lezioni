import json, re, numpy as np
exec(open('align2.py').read().split("res=[]")[0])
U=json.load(open('units.json'))
al=[l.split(None,3) for l in open('al.txt')]
t0=[float(a[1]) for a in al]; sc=[float(a[2]) for a in al]
n=len(U)
# anchors: LIS on times among score>=0.45
cand=[i for i in range(n) if sc[i]>=0.45]
# longest nondecreasing subsequence
import bisect
best=[]; prevp={}
tails=[]; idx=[]
for i in cand:
    k=bisect.bisect_right(tails,t0[i])
    if k==len(tails): tails.append(t0[i]); idx.append(i)
    else: tails[k]=t0[i]; idx[k]=i
    prevp[i]=idx[k-1] if k>0 else None
seq=[]; c=idx[-1]
while c is not None: seq.append(c); c=prevp[c]
anch=sorted(seq)
T=[None]*n
for i in anch: T[i]=t0[i]
# re-search non-anchors inside neighbours' window
tkeys_arr=tkeys
def best_in(ui,a,b):
    u=U[ui]; uw=[norm(w) for w in u.split()]; uw=[w for w in uw if w and w not in STOP and len(w)>2]
    ks=set(key(w) for w in uw); L=int(max(8,len(uw)*1.9))
    hit=np.array([1.0 if k in ks else 0.0 for k in tkeys_arr]); cs=np.concatenate([[0],np.cumsum(hit)])
    best=(-1,None)
    for p in range(a,max(a+1,b-3)):
        s=(cs[min(N,p+L)]-cs[p])/max(1,len(ks))
        if s>best[0]+1e-9: best=(s,p)
    p=best[1]; 
    while p<min(N-1,best[1]+L) and tkeys_arr[p] not in ks: p+=1
    return p,best[0]
wi={i:int(al[i][0]) for i in range(n)}
widx=[None]*n
import json as J
alj=J.load(open('al.json'))
for i in anch: widx[i]=alj[i]['w']
for i in range(n):
    if T[i] is not None: continue
    a=max([j for j in anch if j<i],default=None); b=min([j for j in anch if j>i],default=None)
    wa=widx[a]+1 if a is not None else 0
    wb=widx[b] if b is not None else N
    if wb-wa<4: p=wa; s=0
    else: p,s=best_in(i,wa,wb)
    T[i]=float(tt[p]); widx[i]=int(p); 
    # keep monotone for later ones: treat as soft anchor
    anch=sorted(anch+[i]) if s>=0.3 else anch
# final monotone
for i in range(1,n):
    if T[i]<T[i-1]: T[i]=T[i-1]+0.01
json.dump(T,open('T.json','w'))
# snap to ASR segment starts: choose latest segment start <= T+0.5 within 4 s
segst=[s['inizio'] for s in S]
Tsnap=[]
for t in T:
    c=[x for x in segst if x<=t+0.6 and t-x<4]
    Tsnap.append(max(c) if c else t)
for i in range(1,n):
    if Tsnap[i]<=Tsnap[i-1]: Tsnap[i]=Tsnap[i-1]+0.01
json.dump(Tsnap,open('Tsnap.json','w'))
for i in range(n): print(i,'%.1f'%Tsnap[i],'*' if i in set(cand) else ' ',U[i][:55])
