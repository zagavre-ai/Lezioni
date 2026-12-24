# -*- coding: utf-8 -*-
import json,re,numpy as np
from align import W,norm
from units import units
STOP=set("della delle degli dello nella nelle negli nello sulla sulle sugli sono viene vengono quella quello questo questa queste questi anche invece quindi dove sono come cosi cio che per con una uno gli dei del dal dai dalla alla alle agli alle nel nei sul sui non piu loro essere stato stata hanno hanno ogni tra fra ovvero molto molta molti molte tutto tutti tutta tutte".split())
def stems(toks): 
    return [t[:5] for t in toks if len(t)>3 and t not in STOP]
WS=[w[:5] for t,w in W]
K=len(W)
def score_matrix(units_):
    M=np.zeros((len(units_),K))
    for i,u in enumerate(units_):
        S=sorted(set(stems([norm(x) for x in u['text'].split()])))
        n=len(S); L=int(len(u['text'].split())*1.4)+12
        tot=np.zeros(K+1)
        for s in S:
            ind=np.array([1.0 if w==s else 0.0 for w in WS]); c=np.concatenate([[0],np.cumsum(ind)])
            hi=np.minimum(np.arange(K)+L,K); win=c[hi]-c[np.arange(K)]
            tot[:K]+=np.minimum(win,1)
        M[i]=tot[:K]/max(n,1)
    return M
def dp(M,gap=4):
    U,K=M.shape; best=np.full((U,K),-1e9); arg=np.zeros((U,K),int)
    best[0]=M[0]
    for i in range(1,U):
        run=np.maximum.accumulate(best[i-1]); ra=np.zeros(K,int); cur=0
        # argmax prefix
        m=-1e9; a=0
        for k in range(K):
            if best[i-1][k]>m: m=best[i-1][k]; a=k
            ra[k]=a
        for k in range(K):
            kk=k-gap
            if kk>=0: best[i][k]=M[i][k]+run[kk]; arg[i][k]=ra[kk]
            else: best[i][k]=-1e9
    k=int(np.argmax(best[-1])); path=[k]
    for i in range(U-1,0,-1):
        k=int(arg[i][k]); path.append(k)
    return path[::-1]
def refine(u,k):
    f=[norm(x) for x in u['text'].split()][:7]; fs=set(stems(f)) or set(x[:5] for x in f)
    bk=k;bs=-1
    for kk in range(max(0,k-10),min(K-6,k+12)):
        win=set(WS[kk:kk+10]); s=len(fs&win)-0.02*abs(kk-k)
        if s>bs: bs=s;bk=kk
    return bk
def align():
    U=units(); M=score_matrix(U); p=dp(M)
    for u,k,row in zip(U,p,M):
        k2=refine(u,k); u['k']=k2; u['t0']=W[k2][0]; u['score']=round(float(row[k]),2)
    return U
if __name__=='__main__':
    R=align()
    for u in R: print('%7.1f %.2f s%-2d %s'%(u['t0'],u['score'],u['slide'],u['text'][:70]))
