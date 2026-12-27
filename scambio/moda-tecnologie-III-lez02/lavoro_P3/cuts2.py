import json,numpy as np
db=np.load('../p3/db10ms.npy'); T=json.load(open('trasc.json'))
THR=-31.0
q=db<THR
def run_edges(lo,hi):
    # quiet runs in frame range
    runs=[];i=lo
    while i<hi:
        if q[i]:
            j=i
            while j<hi and q[j]: j+=1
            runs.append((i,j)); i=j
        else: i+=1
    return runs
ARG=[('C1',5077.0,5329.0),('C2',5329.0,5809.0),('C3',5809.0,6233.0),('C4',6233.0,6908.0),('C5',6908.0,7259.0)]
segs=T
def seg_between(a,b): return [s for s in segs if s['inizio']>=a-0.5 and s['inizio']<b-0.5]
out={}
for name,a,b in ARG:
    ss=seg_between(a,b)
    s0=ss[0]['inizio']; s1=ss[-1]['fine']
    # start: back to quiet
    i=int(s0*100)
    k=i
    while k>0 and not q[k-10:k].all(): k-=1
    start=(k)/100.0
    start=min(start,s0-0.1) if s0-start<1.5 else s0-0.3
    j=int(s1*100)
    k=j
    while k<len(q)-12 and not q[k:k+15].all(): k+=1
    end=k/100.0+0.1
    if end-s1>2.0: end=s1+0.4
    out[name]=(round(start,2),round(end,2))
print(out)
# cut intervals inside each arg: quiet runs >=1.25s -> keep 0.3 each side
res={}
for name,(st,en) in out.items():
    keep=[];cur=st;cuts=0;saved=0
    for (i,j) in run_edges(int(st*100),int(en*100)):
        L=(j-i)/100
        if L>=1.25:
            c0=i/100+0.3; c1=j/100-0.3
            # snap to 30fps
            c0=np.ceil(c0*30)/30; c1=np.floor(c1*30)/30
            if c1-c0>0.1:
                keep.append((cur,c0)); cur=c1; cuts+=1; saved+=c1-c0
    keep.append((cur,en))
    res[name]={'start':st,'end':en,'keep':[(round(a,4),round(b,4)) for a,b in keep],'cuts':cuts,'saved':round(saved,1)}
    print(name,st,en,round(en-st,1),'cuts',cuts,'saved',round(saved,1))
json.dump(res,open('cuts.json','w'))
