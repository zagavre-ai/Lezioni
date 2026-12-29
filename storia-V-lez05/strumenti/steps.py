import sys, subprocess, numpy as np
f, t0, dur = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
fps = 30
r = subprocess.run(['nice','ffmpeg','-v','error','-threads','2','-ss',str(t0),'-t',str(dur),'-i',f,'-vf',f'fps={fps},scale=480:270,format=gray','-f','rawvideo','-'],capture_output=True)
a = np.frombuffer(r.stdout, np.uint8).reshape(-1,270,480).astype(np.int16)
d = np.abs(np.diff(a,axis=0)).mean(axis=(1,2))
print(len(a),'frames')
# stampa i tempi dove diff>0.05, raggruppati
prev=None; grp=[]
for i,v in enumerate(d):
    if v>0.04:
        t=t0+(i+1)/fps
        if grp and t-grp[-1][0]>0.2: print(f'{grp[0][0]:.2f}-{grp[-1][0]:.2f} max {max(x[1] for x in grp):.2f}'); grp=[]
        grp.append((t,v))
if grp: print(f'{grp[0][0]:.2f}-{grp[-1][0]:.2f} max {max(x[1] for x in grp):.2f}')
