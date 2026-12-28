import sys,os,json,subprocess,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from core import *
import prof
def rd(f,ss=None,t=None):
    c=['ffmpeg','-v','error']+(['-ss',str(ss),'-t',str(t)] if ss is not None else [])+['-i',f,'-vn','-ac','1','-ar','16000','-f','s16le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.int16).astype(float)
def ratio(x):
    X=np.abs(np.fft.rfft(x*np.hanning(len(x))))**2; f=np.fft.rfftfreq(len(x),1/16000)
    return 10*np.log10(X[f>4000].sum()/X[f>100].sum())
res={}
for ch,e in prof.edl.items():
    d=e['dur']; s=min(60,max(0,d/2-30))
    o=rd(prof.SRC,e['t0']+s,60); p=rd(OUT+'pezzi/P_%s.wav'%ch,s,60)
    res[ch]=(round(ratio(o),1),round(ratio(p),1)); print(ch,res[ch],flush=True)
json.dump(res,open(OUT+'timbre.json','w'))
