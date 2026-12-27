import sys,subprocess,numpy as np
def spec(f,ss=None,t=None):
    c=['ffmpeg','-v','error']+(['-ss',str(ss),'-t',str(t)] if ss is not None else [])+['-i',f,'-vn','-ac','1','-ar','48000','-f','f32le','-']
    x=np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32)
    X=np.abs(np.fft.rfft(x*np.hanning(len(x))))**2; fr=np.fft.rfftfreq(len(x),1/48000)
    hi=X[fr>4000].sum(); lo=X[fr>100].sum()
    return 10*np.log10(hi/lo)
if __name__=='__main__':
    print(round(spec(sys.argv[1]),1))
