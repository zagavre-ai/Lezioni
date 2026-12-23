# Timbro (energia >4 kHz meno energia >100 Hz, dB) dei pezzi del docente: originale vs montato; pause mute oltre 2,5 s; fotogrammi
import json,subprocess,sys,numpy as np
from lezione import *
def pcm(f,ss=None,t=None):
    c=['ffmpeg','-v','error']+(['-ss',str(ss)] if ss is not None else [])+(['-t',str(t)] if t else [])+['-i',f,'-vn','-ac','1','-ar','16000','-f','f32le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32)
def timbro(x):
    n=1024;fr=len(x)//n; X=x[:fr*n].reshape(fr,n); e=(X**2).mean(1); keep=e>np.percentile(e,50)
    w=np.hanning(n); S=np.abs(np.fft.rfft(X[keep]*w,axis=1))**2; f=np.fft.rfftfreq(n,1/16000)
    p100=S[:,f>=100].sum(); p4=S[:,f>=4000].sum(); return 10*np.log10(p4/p100)
if __name__=='__main__':
    V,TL=sys.argv[1:3]; piano=json.load(open(f'{W}/piano_prof.json')); tl=json.load(open(TL))
    print('| pezzo | originale dB | montato dB | differenza |\n|---|---|---|---|')
    for n,t,d in tl:
        if n.startswith('D') and n[1:].isdigit():
            pp=piano[int(n[1:])]; o=timbro(pcm(VIDEO,pp['da'],pp['a']-pp['da'])); m=timbro(pcm(V,t+0.4,d-0.8))
            print(f'| {n} | {o:.1f} | {m:.1f} | {m-o:+.1f} |')
