# piano di taglio dei pezzi della prof: intervalli sorgente da tenere, pause tra frasi >1.2 s accorciate a 0.6 s
import json,sys,subprocess,numpy as np
sys.path.insert(0,'/work/build')
from contenuti import ARG
segs=json.load(open('/work/trasc.json'))
FILL={20,160}   # "Um" e "Can you kidda": esitazioni pure, tolte
a=subprocess.run(['ffmpeg','-v','error','-i','/work/prof.mp4','-vn','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
x=np.frombuffer(a,np.int16).astype(np.float32)/32768; SR=16000
np.save('/work/aud16.npy',x)
def rms(t0,t1):
    s=x[int(t0*SR):int(t1*SR)]; return float(np.sqrt((s**2).mean())) if len(s) else 0
def quiet(t,w=0.12):   # il punto piu silenzioso (finestra 20 ms) entro +-w
    best=t;bv=9
    for u in np.arange(t-w,t+w,0.01):
        v=rms(u,u+0.02)
        if v<bv: bv=v;best=u
    return round(float(best),3)
piani={}
for A in ARG:
    a,b=A['segs']; ids=[i for i in range(a,b+1) if i not in FILL]
    first=segs[ids[0]]['inizio']; last=segs[ids[-1]]['fine']
    PAD=0.5
    t0=quiet(first-PAD*0.6); t1=quiet(last+PAD*0.6)
    iv=[]; cur=t0; notes=[]
    for p,q in zip(ids,ids[1:]):
        E=segs[p]['fine']; S=segs[q]['inizio']; g=S-E
        frase_finita=segs[p]['testo'].strip()[-1:] in '.?!'
        if g>1.2 and frase_finita:
            c1=quiet(E+0.3,0.1); c2=quiet(S-0.3,0.1)
            if c2>c1+0.1:
                iv.append([cur,c1]); cur=c2; notes.append((round(E,1),round(g,2)))
    # pause dovute ai segmenti-filler saltati
    iv.append([cur,t1])
    # unisci eventuali filler interni: gli intervalli coprono comunque anche i filler (restano nel parlato) -> tolgili
    out=[]
    for s0,s1 in iv:
        pts=[s0]
        for f in FILL:
            if a<=f<=b and s0<segs[f]['inizio']<s1:
                pts+= [segs[f]['inizio']-0.05, segs[f]['fine']+0.05] if False else []
        out.append([s0,s1])
    piani[A['n']]=dict(iv=out,prime=segs[ids[0]]['testo'][:60],ultime=segs[ids[-1]]['testo'][-70:],t0=t0,t1=t1,tagli=notes,
        dur=sum(e-s for s,e in out))
    print(A['n'],'%.1f-%.1f'%(t0,t1),'durata %.1f'%piani[A['n']]['dur'],'pause accorciate',len(notes),'| rms inizio %.4f fine %.4f'%(rms(t0,t0+0.05),rms(t1-0.05,t1)))
json.dump(piani,open('piani.json','w'),indent=1)
