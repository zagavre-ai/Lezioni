import sys,numpy as np,subprocess
def load(f):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(raw,dtype=np.float32)
def ratio(x):
    n=2**16;E=np.zeros(n//2+1);c=0
    for i in range(0,len(x)-n,n*2):
        s=np.abs(np.fft.rfft(x[i:i+n]*np.hanning(n)))**2;E+=s;c+=1
    fr=np.fft.rfftfreq(n,1/48000)
    hi=E[fr>4000].sum();lo=E[fr>100].sum()
    return 10*np.log10(hi/lo)
for f in sys.argv[1:]: print(f,round(ratio(load(f)),2),'dB')
