import sys, subprocess, numpy as np
def spettro(cmd_af, src, ss=300, t=300):
    c = ['ffmpeg','-v','error','-ss',str(ss),'-t',str(t),'-i',src,'-vn','-ac','1','-ar','16000']+(['-af',cmd_af] if cmd_af else [])+['-f','s16le','-']
    x = np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.int16).astype(float)/32768
    n=2048; w=np.hanning(n); acc=np.zeros(n//2+1)
    for i in range(0,len(x)-n,n): acc+=np.abs(np.fft.rfft(x[i:i+n]*w))**2
    f=np.fft.rfftfreq(n,1/16000); lf=acc[f>=100].sum(); hf=acc[f>=4000].sum()
    return 10*np.log10(hf/lf)
if __name__=='__main__':
    src=sys.argv[1]; af=sys.argv[2] if len(sys.argv)>2 else ''
    print('originale %.1f dB' % spettro('',src)); print('elaborato %.1f dB' % spettro(af,src))
