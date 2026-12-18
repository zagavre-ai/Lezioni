# audio pulito del docente (-16 LUFS) e pause lunghe da accorciare
import numpy as np,subprocess,json,os
from lib import *
AUD=B+'aud.wav'
if not os.path.exists(AUD):
    sh(['ffmpeg','-y','-v','error','-i',SRC,'-vn','-af','highpass=f=80,afftdn=nr=8:nf=-45,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000','-ac','2','-ar','48000',AUD])
if not os.path.exists(B+'cuts.json'):
    r=subprocess.run(['ffmpeg','-v','error','-i',AUD,'-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout
    x=np.frombuffer(r,dtype=np.int16).astype(np.float32)/32768
    n=160;f=x[:len(x)//n*n].reshape(-1,n);rms=20*np.log10(np.sqrt((f**2).mean(1))+1e-9)
    thr=np.percentile(rms,10)+6;print('soglia',thr,np.percentile(rms,[5,10,50,90]))
    sil=rms<thr;cuts=[];i=0
    while i<len(sil):
        if sil[i]:
            j=i
            while j<len(sil) and sil[j]:j+=1
            L=(j-i)*0.02
            if L>=2.2:cuts.append((round(i*0.02+0.6,2),round(j*0.02-0.4,2)))  # tengo 0,6 s prima e 0,4 dopo: 1,0 s di pausa
            i=j
        else:i+=1
    json.dump(cuts,open(B+'cuts.json','w'));print(len(cuts),cuts)
