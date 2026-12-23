import sys,subprocess,numpy as np
def bande(path,t0=None,t1=None):
    cmd=['ffmpeg','-v','error']+(['-ss',str(t0),'-to',str(t1)] if t0 is not None else [])+['-i',path,'-vn','-ac','1','-ar','16000','-f','s16le','-']
    x=np.frombuffer(subprocess.run(cmd,capture_output=True).stdout,np.int16).astype(np.float64)/32768
    n=4096; w=np.hanning(n); P=None; k=0
    for i in range(0,len(x)-n,n//2):
        f=np.abs(np.fft.rfft(x[i:i+n]*w))**2
        if f.sum()<1e-6*n: continue   # silenzio
        P=f if P is None else P+f; k+=1
    fr=np.fft.rfftfreq(n,1/16000)
    e=lambda a,b: P[(fr>=a)&(fr<b)].sum()
    return 10*np.log10(e(4000,8000)/e(100,8000))
if __name__=='__main__':
    for p in sys.argv[1:]: print(p, round(bande(p),2),'dB (>4kHz rispetto a >100Hz)')
