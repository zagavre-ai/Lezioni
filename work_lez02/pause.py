import numpy as np,json,bisect
W='/home/user/w/'
e=np.load(W+'env.npy')  # 50ms frames
tr=json.load(open(W+'trasc.json'))
segs=[]
for sg in tr:segs.append((sg['inizio'],sg['fine'],sg['parole']))
# parole inizio/fine per frase: uso gap tra fine di un segmento e inizio del successivo + gap tra parole
ws=[t for sg in tr for t,_ in sg['parole']]
cand=[]
for i in range(len(ws)-1):
    if ws[i+1]-ws[i]>1.0:cand.append((ws[i]+0.2,ws[i+1]))
cuts=[]  # (a,b) da rimuovere
T=len(e)*0.05
for a,b in cand:
    fa=int(a/0.05);fb=int(b/0.05)
    run=0;best=None;cs=None
    for f in range(fa,min(fb,len(e))):
        if e[f]<-31:
            if cs is None:cs=f
        else:
            if cs is not None and (best is None or f-cs>best[1]-best[0]):best=(cs,f)
            cs=None
    if cs is not None and (best is None or fb-cs>best[1]-best[0]):best=(cs,fb)
    if best and (best[1]-best[0])*0.05>=1.25:
        s=best[0]*0.05;t=best[1]*0.05
        cuts.append((round(s+0.30,3),round(t-0.30,3)))   # resta 0,6 s
cuts=[c for c in cuts if c[1]-c[0]>0.05]
print(len(cuts),'pause accorciate, tolti',round(sum(b-a for a,b in cuts),1),'s')
keep=[];p=0.0
for a,b in cuts:keep.append((p,a));p=b
keep.append((p,T))
json.dump({'cuts':cuts,'keep':keep},open(W+'prod/keep.json','w'))
