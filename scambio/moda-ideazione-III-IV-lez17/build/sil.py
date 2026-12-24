import numpy as np, wave, json
def runs(th=-33,minlen=0.4):
    w=wave.open('/work/lez17/a16.wav'); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768
    fr=320; n=len(x)//fr; r=np.sqrt((x[:n*fr].reshape(n,fr)**2).mean(1)); db=20*np.log10(r+1e-9)
    # lisciatura: media mobile 3 frame
    db=np.convolve(db,np.ones(3)/3,'same')
    sil=db<th; out=[];s=None
    for i,v in enumerate(sil):
        if v and s is None: s=i
        if not v and s is not None:
            if (i-s)*0.02>=minlen: out.append((s*0.02,i*0.02))
            s=None
    return out
if __name__=='__main__':
    R=runs(); print(len(R),'silenzi >=0.4s; >1.2s:',sum(1 for a,b in R if b-a>1.2),'; >2.5s:',sum(1 for a,b in R if b-a>2.5))
    print([ (round(a,1),round(b-a,1)) for a,b in R if b-a>1.2][:60])
