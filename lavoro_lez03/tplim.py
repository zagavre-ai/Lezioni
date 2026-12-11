import soundfile as sf, numpy as np
from scipy.signal import resample_poly
from scipy.ndimage import minimum_filter1d, uniform_filter1d
def tp_limit(x, thr=0.84, win=288):
    # x mono float 48k; returns limited
    n=len(x); g=np.ones(n)
    CH=48000*20
    for s in range(0,n,CH):
        a=max(0,s-480); b=min(n,s+CH+480)
        y=resample_poly(x[a:b],4,1)
        pk=np.abs(y).reshape(-1,4).max(1) if len(y)%4==0 else np.abs(y[:len(y)//4*4]).reshape(-1,4).max(1)
        gg=np.minimum(1,thr/np.maximum(pk,1e-9))
        g[a:a+len(gg)]=np.minimum(g[a:a+len(gg)],gg)
    g2=minimum_filter1d(g,win)
    g3=uniform_filter1d(g2,win//2*2+1)
    g3=np.minimum(g3,g)  # never exceed
    return x*g3
if __name__=='__main__':
    x,sr=sf.read('prof/pre48.wav')
    y=tp_limit(x)
    sf.write('prof/clean48.wav',y.astype(np.float32),sr,subtype='PCM_16')
    z=resample_poly(y,4,1); print('TP',20*np.log10(np.abs(z).max()))
