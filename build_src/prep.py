import json, numpy as np, subprocess, wave, sys
S=json.load(open('/home/user/work/trasc/lez16.json'))
SR=48000
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
X=load('/home/user/work/aud/pulito.wav')
ends=lambda s: s['testo'].rstrip().endswith(('.','?','!'))
def seg_near(t):
    c=[i for i in range(1,len(S)) if ends(S[i-1])]
    return min(c,key=lambda i:abs(S[i]['inizio']-t))
CUT=[('A1a',150.98),('A1b',306.9),('A2a',665.99),('A2b',783.2),('A2c',('M',1463.0,1463.16)),('A2d',1722.0),('A3a','M'),('A3b',2040.0),('A3c',2347.9),('A4a',2405.4),('A4b',2741.7),('A5a',3051.49),('A5b',3107.4),('A5c',3340.1)]
# (nome, fine_prec, inizio_succ)
J=[('INTRO',None,1.65)]
for n,t in CUT:
    if t=='M': J.append((n,1778.17+0.10,1778.41))
    elif isinstance(t,tuple): J.append((n,t[1],t[2]))
    else:
        i=seg_near(t); J.append((n,S[i-1]['fine'],S[i]['inizio']))
J.append(('FINE',S[-1]['fine']+0.3,None))
def quiet(a,b):
    # punto di minima energia tra a e b (o attorno al punto medio se stretto)
    m=(a+b)/2; lo=max(a,m-0.25); hi=min(b,m+0.25)
    if hi-lo<0.05: return m
    best=None
    for i in range(int(lo*SR),int(hi*SR)-480,240):
        e=float((X[i:i+480]**2).mean())
        if best is None or e<best[0]: best=(e,i)
    return (best[1]+240)/SR
PEZZI={}
LT={}
rep=[]
for k in range(len(J)-1):
    n,_,a0=J[k]; n2,b0,_=J[k+1]; a1=J[k+1][2]
    ta=a0-0.15 if k>0 else a0
    if k>0: ta=max(ta, J[k][1]+0.01)
    if k>0 and J[k][2]-J[k][1]<0.6: ta=quiet(J[k][1],J[k][2])
    tb=min(b0+0.30, J[k+1][2]-0.01) if n2!='FINE' else b0
    if n2!='FINE' and J[k+1][2]-J[k+1][1]<0.6: tb=quiet(J[k+1][1],J[k+1][2])
    # segmenti inclusi
    segs=[s for s in S if s['inizio']>=a0-0.01 and s['fine']<=tb+0.4]
    # range con pause accorciate (>1.2 s tra due frasi -> 0.6 s)
    ranges=[]; cur=[ta,None]
    for p,q in zip(segs,segs[1:]):
        gap=q['inizio']-p['fine']
        if gap>1.2 and ends(p):
            ranges.append([cur[0],p['fine']+0.30]); cur=[q['inizio']-0.30,None]
    ranges.append([cur[0],tb])
    PEZZI[n]=ranges
    la=(ta-(J[k][1] if k>0 else -1e9))-0.06 if k>0 else 0.0
    ta2=(J[k+1][2]-0.15)-tb-0.04 if n2!='FINE' else 0.4
    LT[n]=[round(max(0,min(0.45,la)),2) if k>0 else 0.0, round(max(0,min(0.45,ta2)),2)]
    dur=sum(b-a for a,b in ranges)
    rep.append((n,round(ta,2),round(tb,2),round(dur,1),len(ranges)-1))
    # tabella tagli
    last=[s for s in segs if s['fine']<=tb][-1]['testo']
    first=segs[0]['testo']
    print(f"{n:6s} src {ta:7.1f}-{tb:7.1f}  out {dur:6.1f}s  pause_accorciate={len(ranges)-1}\n        inizia: {first[:70]}\n        finisce: ...{last[-70:]}")
json.dump(PEZZI,open('pezzi.json','w'));json.dump(LT,open('lt.json','w'));print(LT)
