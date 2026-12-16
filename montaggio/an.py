import json, numpy as np
s=json.load(open('/work/lez05/trasc.json'))
env=np.load('/work/lez05/env.npy')   # 20ms frames
FR=0.02
# parole con tempi
W=[]
for seg in s:
    cur=None
    for t,p in seg['parole']:
        if p.startswith(' ') or cur is None:
            if cur: W.append(cur)
            cur=[t,p.strip(),seg['inizio']]
        else: cur[1]+=p
    if cur: W.append(cur)
# fine parola ~ inizio successiva (max 0.5) 
for i,w in enumerate(W):
    nxt=W[i+1][0] if i+1<len(W) else w[0]+0.4
    w.append(min(nxt,w[0]+0.5))
# silenzi
thr=-33
sil=env<thr
runs=[];i=0
while i<len(sil):
    if sil[i]:
        j=i
        while j<len(sil) and sil[j]: j+=1
        if (j-i)*FR>=0.25: runs.append((i*FR,j*FR))
        i=j
    else: i+=1
json.dump({'W':W,'sil':runs},open('an.json','w'))
print(len(W),len(runs),[ (round(a,1),round(b-a,1)) for a,b in runs if b-a>=1.2][:40], sum(1 for a,b in runs if b-a>=1.2))
