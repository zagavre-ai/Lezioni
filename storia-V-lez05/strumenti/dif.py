import sys, subprocess, numpy as np
f, t0, dur = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); fps=30
r = subprocess.run(['nice','ffmpeg','-v','error','-threads','2','-ss',str(t0),'-t',str(dur),'-i',f,'-vf',f'fps={fps},scale=480:270,format=gray','-f','rawvideo','-'],capture_output=True)
a = np.frombuffer(r.stdout, np.uint8).reshape(-1,270,480).astype(np.int16)
d = np.abs(np.diff(a,axis=0)).mean(axis=(1,2))
print(' '.join(f'{t0+(i+1)/fps:.2f}:{v:.1f}' for i,v in enumerate(d)))
