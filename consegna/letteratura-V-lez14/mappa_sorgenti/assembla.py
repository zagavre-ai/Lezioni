import json,os
from PIL import Image
W='/tmp/claude-0/s/546421751065/scratchpad/work/letteratura-V-lez14'
T0V=2489.6333;TM=2487.26667;N=3873
loc=lambda t:T0V+t-TM
ev=json.load(open(f'{W}/ev.json'))
ev=sorted([(loc(t),p,s) for t,p,s in ev],key=lambda e:e[0])
# dedupe stesso istante
ded=[]
for e in ev:
    if ded and abs(ded[-1][0]-e[0])<1e-6: ded[-1]=e
    else: ded.append(e)
ev=ded
fr=[None]*N
F=lambda t:int(round(t*30))
img={}
def L(p):
    if p not in img: img[p]=Image.open(p).convert('RGB')
    return img[p]
quiz=f'{W}/quiz.png';gl=f'{W}/gloss.png'
# base: quiz fino all'inizio dissolvenza, poi sequenza stati
seq=[(0,quiz,'Q')]+[(max(e[0],1.4),e[1],e[2]) for e in ev]
dis0=0.35;dis1=1.40
# fine: overview -> glossario
end0=F(2614.3-TM);end1=F(2615.1-TM)
bounds=[F(s[0]) for s in seq]+[N]
cur=0
for i,(t,p,s) in enumerate(seq):
    a=bounds[i];b=bounds[i+1]
    for f in range(a,b): fr[f]=('i',p)
# dissolvenze
def blend(f0,f1,pa,pb,tag):
    for k,f in enumerate(range(f0,f1)):
        al=(k+1)/(f1-f0+1)
        out=f'{W}/dis/{tag}_{f}.png'
        if not os.path.exists(out): Image.blend(L(pa),L(pb),al).save(out)
        fr[f]=('i',out)
# quiz -> primo stato
blend(F(dis0),F(dis1),quiz,ev[0][1],'q')
# cambi di stato
for i in range(1,len(ev)):
    d=0.30 if ev[i][2]!=ev[i-1][2] else 0.15
    f0=F(ev[i][0]-0.05);blend(f0,f0+F(d),ev[i-1][1],ev[i][1],f'e{i}')
# fine
last=ev[-1][1]
for f in range(end0,N): fr[f]=('i',gl)
blend(end0,end1,last,gl,'fin')
# fotogrammi prima di dis0: quiz
for f in range(0,F(dis0)): fr[f]=('i',quiz)
# concat
runs=[];
for f in range(N):
    p=fr[f][1]
    if runs and runs[-1][0]==p: runs[-1][1]+=1
    else: runs.append([p,1])
with open(f'{W}/mid.txt','w') as o:
    for p,n in runs: o.write(f"file '{p}'\nduration {n/30:.6f}\n")
    o.write(f"file '{runs[-1][0]}'\n")
print(len(runs),sum(n for _,n in runs))
