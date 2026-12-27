import subprocess,numpy as np,sys
def rd(f,ss=None,t=None):
    c=['ffmpeg','-v','error']+(['-ss',str(ss)] if ss is not None else [])+(['-t',str(t)] if t else [])+['-i',f,'-vn','-ac','1','-ar','16000','-f','s16le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.int16).astype(float)
def tim(x):
    n=16384; acc=np.zeros(n//2+1)
    for i in range(0,len(x)-n,n):
        acc+=np.abs(np.fft.rfft(x[i:i+n]*np.hanning(n)))**2
    f=np.fft.rfftfreq(n,1/16000)
    hi=acc[f>=4000].sum(); lo=acc[f>=100].sum()
    return 10*np.log10(hi/lo)
if __name__=='__main__':
    for name,a,b in [('D1',0,304),('D2a',305,880),('D3',1312,1542),('D4a',1542,1658)]:
        o=tim(rd('/tmp/lez/w/orig.mp4',a,b-a)); m=tim(rd(f'/tmp/lez/work/out/{name}.mp4' if name!='D4a' else '/tmp/lez/work/out/D4.mp4'))
        print(name,'orig %.1f dB  montato %.1f dB  diff %.1f'%(o,m,m-o))
