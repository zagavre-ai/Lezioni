import numpy as np, subprocess, sys
src=sys.argv[1]; dur=float(sys.argv[2])
W,H=1092,614
res=[]
t=0
while t<dur-1:
    raw=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-t','12','-i',src,'-vf','fps=2,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    n=len(raw)//(W*H)
    if n>=4:
        a=np.frombuffer(raw[:n*W*H],np.uint8).reshape(n,H,W).astype(float)
        s=a.std(0); m=s>6
        m[:, :400]=False
        ys,xs=np.where(m)
        if len(xs)>500:
            res.append((t,int(np.percentile(xs,1)),int(np.percentile(xs,99)),int(np.percentile(ys,1)),int(np.percentile(ys,99))))
    t+=12
for r in res: print(r)
