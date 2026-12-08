# Tagli del docente: intervalli sulla registrazione, a frase intera, nelle pause (0,15 s prima della frase che segue)
import json,sys
sys.path.insert(0,'/home/user/w/b'); sys.path.insert(0,'/home/user/Lezioni/kit/tools')
import numpy as np,subprocess,piano
FPS=30; q=lambda t: round(t*FPS)/FPS
SEG=json.load(open('/home/user/w/lav/trascr.json'))
_x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','/home/user/w/work/orig.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
def quiet(t,lo,hi):
    """punto più silenzioso (finestra 100 ms) tra lo e hi"""
    sr=16000;w=1600;a=max(0,int(lo*sr));b=min(len(_x)-w,int(hi*sr));best=None
    for i in range(a,max(a+1,b),160):
        e=float((_x[i:i+w]**2).mean())
        if best is None or e<best[0]: best=(e,i)
    return (best[1]+w/2)/sr
def intervalli(a,b):
    segs=[s for s in SEG if s['inizio']>=a-0.05 and s['fine']<=b+0.15 and round(s['inizio'],1) not in piano.DROP]
    out=[];cur=[segs[0]['inizio'],segs[0]['fine']];prev=segs[0]
    allseg=SEG
    for s in segs[1:]:
        # c'è un segmento scartato tra prev e s?
        dropped=[d for d in allseg if prev['fine']<=d['inizio']<s['inizio'] and round(d['inizio'],1) in piano.DROP]
        gap=s['inizio']-prev['fine']
        if dropped or gap>2.5:
            keep_end=prev['fine']+(0.35 if dropped else 0.5)
            keep_start=s['inizio']-(0.15 if dropped else 0.5)
            if keep_start<=keep_end: keep_end=keep_start=(prev['fine']+s['inizio'])/2
            out.append((cur[0],keep_end)); cur=[keep_start,s['fine']]
        else: cur[1]=s['fine']
        prev=s
    out.append((cur[0],cur[1]))
    # primo/ultimo: attacco 0,15 s prima della prima parola, coda 0,25 s
    res=[]
    for i,(x,y) in enumerate(out):
        x0=x-0.15 if i==0 else x; y0=y+0.25 if i==len(out)-1 else y
        res.append((x0,y0))
    # aggancio dei tagli interni al punto più silenzioso entro ±0,12 s e a fotogramma intero
    fin=[]
    for i,(x,y) in enumerate(res):
        if i>0: x=quiet(x,x-0.12,x+0.12)
        if i<len(res)-1: y=quiet(y,y-0.12,y+0.12)
        fin.append((q(x),q(y)))
    # evita sovrapposizioni
    for i in range(1,len(fin)):
        if fin[i][0]<fin[i-1][1]: fin[i]=(fin[i-1][1],fin[i][1])
    return fin
def tutti():
    R={}
    for n,arg,a,b,sl in piano.PEZZI: R[n]=intervalli(a,b)
    return R
def mappa_t(iv,t):
    """tempo sorgente -> tempo nel pezzo"""
    acc=0
    for x,y in iv:
        if t<x: return acc
        if t<=y: return acc+(t-x)
        acc+=y-x
    return acc
if __name__=='__main__':
    R=tutti(); json.dump(R,open('/home/user/w/work/tagli.json','w'),indent=1)
    for n,iv in R.items(): print(n,len(iv),'int; durata',round(sum(y-x for x,y in iv),1),iv[:3])

_C=None
def tutti_cache():
    global _C
    import os
    f='/home/user/w/work/tagli.json'
    if _C is None:
        if os.path.exists(f): _C={k:[tuple(x) for x in v] for k,v in json.load(open(f)).items()}
        else: _C=tutti(); json.dump(_C,open(f,'w'),indent=1)
    return _C
