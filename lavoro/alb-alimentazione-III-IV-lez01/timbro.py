# Timbro: energia sopra 4 kHz meno energia sopra 100 Hz (dB), sul parlato della prof. uso: timbro.py wav_mono_48k [t0 t1 ...]
import sys, numpy as np, subprocess
def misura(f, segs=None):
    x = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','48000','-f','s16le','-'],capture_output=True).stdout, np.int16).astype(float)/32768
    if segs: x = np.concatenate([x[int(a*48000):int(b*48000)] for a,b in segs])
    n=8192; w=np.hanning(n); k=(len(x)//n)
    X=x[:k*n].reshape(k,n)*w; p=(np.abs(np.fft.rfft(X,axis=1))**2).mean(0); fr=np.fft.rfftfreq(n,1/48000)
    e = lambda lo: p[fr>=lo].sum()
    return 10*np.log10(e(4000)/e(100))
if __name__=='__main__':
    print(round(misura(sys.argv[1]),2))
