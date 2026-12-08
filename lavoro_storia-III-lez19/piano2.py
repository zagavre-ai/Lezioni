import json,sys
sys.path.insert(0,'.')
from piano import hits,W
from dati import SCR
# (id, inizio fisso o None); intervalli dell'originale per argomento
ARG={1:(112.75,2682.95,[('F1',112.75),('F2',None),('F3',1341.8),('F4',2027.0),('F5',2033.0),('F6',None),('F7',2261.65),('F8',None),('F9',2596.0)]),
     2:(2682.95,3573.75,[('S1',2682.95),('S2',None),('S3',None),('I1',3166.0),('I2',None),('I3',None)]),
     3:(3573.75,4646.0,[('G1',3573.75),('G2',3616.0),('G3',None),('G4',4018.0),('G5',4280.4)])}
def find(kw,after,end):
    h=hits(kw,after,end)
    for t,k in h:
        if len({k2 for t2,k2 in h if t<=t2<=t+14})>=min(2,len(kw)): return t
    return h[0][0] if h else None
def piano():
    out={}
    for a,(t0,t1,scr) in ARG.items():
        prev=t0-6; L=[]
        for i,(sid,fix) in enumerate(scr):
            sc=SCR[sid]
            if 'img' in sc:
                st=fix
                L.append(dict(sid=sid,start=st,cards=[]));prev=st+4;continue
            nxt=[f for _,f in scr[i+1:] if f is not None]; hend=nxt[0] if nxt else t1
            ct=[]
            for j,kw in enumerate(sc['kw']):
                if j==0 and fix is not None: t=fix
                else:
                    t=find(kw,prev+6,hend)
                    if t is None: t=min(prev+40,hend-10)
                ct.append(t);prev=t
            st=fix if fix is not None else max(ct[0]-2.5,(L[-1]['cards'][-1] if L and L[-1]['cards'] else L[-1]['start'] if L else t0)+5)
            if fix is None: ct[0]=st+2.5 if ct[0]-st>2.5 else ct[0]
            L.append(dict(sid=sid,start=st,cards=ct))
        out[a]=L
    return out
if __name__=='__main__':
    P=piano()
    for a,L in P.items():
        for s in L: print(a,s['sid'],round(s['start']),[round(c) for c in s['cards']])
    json.dump(P,open('piano_slide.json','w'),indent=1)
