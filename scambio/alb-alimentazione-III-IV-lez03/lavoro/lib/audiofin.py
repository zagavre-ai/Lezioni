import sys,subprocess,re,numpy as np,wave,os
P=sys.argv[1]; G=float(sys.argv[2]) if len(sys.argv)>2 else 0.0
L=[re.match(r"file '(.*)'",l).group(1) for l in open(f'/home/work/fin/lista{P}.txt') if l.startswith('file')]
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
SR=48000; out=[]
for f in L:
    d=dur(f); n=int(round(d*SR))
    raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-ac','2','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout
    x=np.frombuffer(raw,dtype=np.int16).reshape(-1,2)
    if len(x)>=n: x=x[:n]
    else: x=np.vstack([x,np.zeros((n-len(x),2),dtype=np.int16)])
    out.append(x)
a=np.vstack(out).astype(np.float32)/32768*10**(G/20)
a=np.tanh(a/0.8)*0.8  # soft clip
raw=(a*32767).astype(np.int16).tobytes()
w=wave.open(f'/home/work/fin/audio{P}.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(raw);w.close()
print(len(a)/SR)
