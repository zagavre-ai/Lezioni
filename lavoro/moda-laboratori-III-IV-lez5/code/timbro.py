import numpy as np,subprocess,sys
def rd(f,ss=0,d=None):
    c=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(d)] if d else [])+['-i',f,'-vn','-ac','1','-ar','48000','-f','s16le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.int16).astype(float)/32768
def ratio(x):
    n=4096;fr=x[:len(x)//n*n].reshape(-1,n)*np.hanning(n)
    rms=np.sqrt((fr**2).mean(1));fr=fr[rms>np.percentile(rms,40)]   # solo parlato
    P=(np.abs(np.fft.rfft(fr,axis=1))**2).sum(0);f=np.fft.rfftfreq(n,1/48000)
    return 10*np.log10(P[f>4000].sum()/P[f>100].sum())
if __name__=='__main__':
    orig,proc,a,d=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4])
    print('originale %.1f dB'%ratio(rd(orig,a,d)),'finale %.1f dB'%ratio(rd(proc,0,d)))
