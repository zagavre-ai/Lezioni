import json,sys,subprocess,numpy as np
sys.path.insert(0,'/home/user/w/b')
from cards import FR
import runall
OUT='/home/user/w/out/'
IDX={p[0]:(p[1],p[2]) for p in runall.P1+runall.P2}
def rms_db(wav,fs=0.02):
    raw=subprocess.run(['ffmpeg','-v','error','-i',wav,'-f','s16le','-ac','1','-ar','48000','-'],capture_output=True).stdout
    x=np.frombuffer(raw,dtype=np.int16).astype(np.float32)/32768; n=int(48000*fs)
    m=len(x)//n; r=np.sqrt(np.mean(x[:m*n].reshape(m,n)**2,axis=1)+1e-12); return 20*np.log10(r)
def tagli(pid,lead=0.7,soglia=1.2,tieni=0.6):
    """intervalli (in secondi del pezzo) da togliere: pause della prof oltre 1,2 s tra due frasi, accorciate a 0,6 s"""
    if pid not in IDX: return []
    d=json.load(open(OUT+pid+'.json')); A0=d['iv'][0][0]; i0,i1=IDX[pid]
    db=rms_db(OUT+pid+'.wav'); lvl=np.percentile(db[db>-80],90); thr=lvl-24
    out=[]
    for i in range(i0,i1):
        b=FR[i]['b'];a=FR[i+1]['a']
        if a-b<=soglia: continue
        w0=lead+(b-A0)-0.5; w1=lead+(a-A0)+0.05
        f0=max(0,int(w0/0.02)); f1=min(len(db),int(w1/0.02)+1)
        q=db[f0:f1]<thr; best=(0,0,0);s=None
        for k,v in enumerate(list(q)+[False]):
            if v and s is None: s=k
            if not v and s is not None:
                if k-s>best[0]: best=(k-s,s,k)
                s=None
        n,s0,s1=best
        if n*0.02>soglia:
            c0=(f0+s0)*0.02+ (tieni/2); c1=(f0+s1)*0.02-(tieni/2)
            c0=np.ceil(c0*30)/30; c1=np.floor(c1*30)/30
            if c1-c0>0.1: out.append((round(c0,4),round(c1,4)))
    return out
if __name__=='__main__':
    for p in sys.argv[1:]:
        t=tagli(p);print(p,len(t),round(sum(b-a for a,b in t),1),t[:4])
