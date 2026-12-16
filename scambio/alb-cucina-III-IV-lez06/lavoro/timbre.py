import sys,subprocess,numpy as np
def rd(f,ss=None,t=None):
    c=['ffmpeg','-v','error']+(['-ss',str(ss),'-t',str(t)] if ss is not None else [])+['-i',f,'-vn','-ac','1','-ar','16000','-f','s16le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.int16).astype(float)
def tim(x):
    X=np.abs(np.fft.rfft(x[:len(x)//1024*1024].reshape(-1,1024)*np.hanning(1024),axis=1))**2; X=X.mean(0); f=np.fft.rfftfreq(1024,1/16000)
    return 10*np.log10(X[f>4000].sum()/X[f>100].sum())
if __name__=='__main__':
    print('originale',round(tim(rd('../w/orig.mp4')),1)); 
    for f in sys.argv[1:]: print(f,round(tim(rd(f)),1))
