import sys,subprocess,json,numpy as np
sys.path.insert(0,'/tmp/claude-0/s/546421751065/scratchpad/work/tools')
import render
from seqs import seqs
B=render.BASE
def measure(cs,ce):
    t0=cs-0.9; dur=ce-cs+3.2
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-t',str(dur),'-i',B+'orig.mp4','-vf','fps=30,crop=1348:655:56:289,scale=337:164,format=gray','-f','rawvideo','-'],capture_output=True)
    a=np.frombuffer(r.stdout,np.uint8).reshape(-1,164,337).astype(float)
    n=len(a)
    dA=np.abs(a-a[:3].mean(0)).mean((1,2)); dB=np.abs(a-a[-3:].mean(0)).mean((1,2))
    thr=0.6
    ts=max(i for i in range(n) if dA[i]<thr and all(dA[:i+1]<thr*1.5))  # ultimo frame ancora = A
    te=min(i for i in range(n) if dB[i]<thr and all(dB[i:]<thr*1.5))
    return t0+ts/30, t0+te/30
out=[]
for q in seqs:
    bs=[render.near(q[0][0]-0.4)]+[render.near(x[1]+0.2) for x in q]
    out.append([measure(*c) for c in bs])
    print(out[-1],flush=True)
json.dump(out,open(B+'dis.json','w'))
