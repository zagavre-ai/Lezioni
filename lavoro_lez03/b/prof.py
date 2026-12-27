# prof.py: intervalli tenuti del parlato della prof per argomento + mappa tempo sorgente -> tempo uscita
import json
W='/home/user/work/'
segs=json.load(open(W+'trasc.json'))
import subprocess
import numpy as np
SPLITS=[(307,'Per',2905.41),(379,'La',3586.95),(386,'Per',3688.84)]   # frasi che iniziano a meta segmento
def _cut(t):
    a=t-0.6
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t','0.7','-i',W+'mat/Lezione.3.-.Gonna.mp4','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)/32768
    e=np.array([np.sqrt(np.mean(x[k:k+480]**2)) for k in range(0,len(x)-480,80)])
    k=int(np.argmin(e[:int(0.62*200)])); return a+k*0.005+0.015
def _split():
    out=[]
    for i,x in enumerate(segs):
        sp=[q for q in SPLITS if q[0]==i]
        if not sp: out.append(x); continue
        _,w0,tt=sp[0]; c=_cut(tt)
        ws=x['parole']; A=[p for p in ws if p[0]<tt-0.01]; B=[p for p in ws if p[0]>=tt-0.01]
        txt=x['testo']; k=txt.find(w0+' ',0)
        import re
        m=[mm.start() for mm in re.finditer(r'(?<=\. )'+w0+' ',txt)]
        j=m[0]
        a=dict(x); a['parole']=A; a['testo']=txt[:j].strip(); a['fine']=c-0.2
        b=dict(x); b['parole']=B; b['testo']=txt[j:].strip(); b['inizio']=c+0.12
        out+= [a,b]
    return out
segs=_split()
RANGE={1:(0,74),2:(75,102),3:(103,119),4:(120,130),5:(131,150),6:(151,177)}
def _idx(t): return min(i for i,x in enumerate(segs) if x['inizio']>=t-0.5)
for n,(t0,t1) in {7:(1767.3,2095.4),8:(2095.5,2371.2),9:(2371.3,2559.7),10:(2559.8,2905.4),11:(2905.5,3187.8),12:(3187.9,3378.8),13:(3378.9,3586.8),14:(3586.9,3688.4),15:(3688.4,1e9)}.items():
    a=_idx(t0); b=max(i for i,x in enumerate(segs) if x['inizio']<t1)
    RANGE[n]=(a,b)
def keep(n,gap_th=1.2,gap_to=0.6):
    a,b=RANGE[n]; iv=[]; cur=None
    for i in range(a,b+1):
        s=segs[i]; st=s['inizio']-0.12; en=s['fine']+0.2
        if cur is None: cur=[max(0,st if i>a else s['inizio']-0.15),en]
        else:
            gap=s['inizio']-segs[i-1]['fine']
            if gap>gap_th:
                cur[1]=segs[i-1]['fine']+gap_to/2; iv.append(cur); cur=[s['inizio']-gap_to/2,en]
            else: cur[1]=max(cur[1],en)   # continuo: tiene l'intervallo vero
    iv.append(cur)
    # evita sovrapposizioni
    for k in range(1,len(iv)):
        if iv[k][0]<iv[k-1][1]: iv[k][0]=iv[k-1][1]
    return iv
class Map:
    def __init__(s,iv):
        s.iv=iv; s.off=[]; o=0
        for a,b in iv: s.off.append(o); o+=b-a
        s.dur=o
    def __call__(s,t):
        for (a,b),o in zip(s.iv,s.off):
            if t<=b: return o+max(0,t-a)
        return s.dur
if __name__=='__main__':
    for n in RANGE:
        iv=keep(n); m=Map(iv); print(n,len(iv),'intervalli, durata',round(m.dur,1),'src',round(sum(b-a for a,b in [(segs[RANGE[n][0]]['inizio'],segs[RANGE[n][1]]['fine'])]),1))
