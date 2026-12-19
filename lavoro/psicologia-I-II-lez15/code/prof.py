import json,subprocess,numpy as np
W='/tmp/claude-0/s/068743447086/scratchpad/w/'
SEG=json.load(open(W+'L15_tr.json'))
SR=48000
# pezzi: (nome, prima seg, ultima seg)
PEZZI=[('INTRO',0,24),('D1a',25,104),('D1b',105,166),('D2a',167,211),('D2b',212,254),
       ('D3a',255,292),('D3b1',293,323),('D3b2',324,346)]
_aud=None
def audio_orig():
    global _aud
    if _aud is None:
        _aud=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',W+'L15.mp4','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    return _aud
def quiet(a,b,margin=0.1):
    """centro della finestra di 100 ms più silenziosa in [a+margin,b-margin]"""
    x=audio_orig(); lo=a+margin; hi=b-margin
    if hi-lo<0.1: return (a+b)/2
    best=None
    t=lo
    while t+0.1<=hi:
        e=float(np.mean(x[int(t*16000):int((t+0.1)*16000)]**2))
        if best is None or e<best[0]: best=(e,t+0.05)
        t+=0.02
    return best[1]
def cut_before(i):
    """punto di taglio nella pausa tra seg i-1 e seg i"""
    a=SEG[i-1]['fine']; b=SEG[i]['inizio']
    if i==0: return max(0,b-0.4)
    gap=b-a
    if gap>=0.45: return b-0.15
    return quiet(a,b,0.02)
def piece_range(a,b):
    s=cut_before(a)
    e=cut_before(b+1) if b+1<len(SEG) else SEG[b]['fine']+0.3
    e=min(e,SEG[b]['fine']+0.9)
    return s,e
def keep_intervals(s,e,maxgap=2.5,tgt=1.0):
    """tratti da tenere: pause oltre maxgap accorciate a tgt, solo fra due segmenti"""
    iv=[];cur=s
    for i in range(len(SEG)-1):
        a=SEG[i]['fine'];b=SEG[i+1]['inizio']
        if a<s or b>e: continue
        if b-a>maxgap:
            iv.append((cur,a+tgt/2)); cur=b-tgt/2
    iv.append((cur,e))
    return iv
if __name__=='__main__':
    for n,a,b in PEZZI:
        s,e=piece_range(a,b)
        w=SEG[b]['testo'].split()[-8:]
        print(n,round(s,2),round(e,2),round(e-s,1),'gap dopo',round(SEG[b+1]['inizio']-SEG[b]['fine'],2) if b+1<len(SEG) else '-',' '.join(w))
        print('   ',keep_intervals(s,e))

CAMS=[(0,119.5,(655,421)),(119.5,1089.5,(888,349)),(1089.5,1e9,(908,343))]
def split_cfg(iv):
    out=[]
    for a,b in iv:
        for lo,hi,xy in CAMS:
            x=max(a,lo);y=min(b,hi)
            if y-x>1/30: out.append((x,y,xy))
    return out
def nframes(iv): return sum(round((b-a)*30) for a,b,_ in split_cfg(iv))
AF="highpass=f=80,afftdn=nr=6:nf=-35,aresample=48000"
def audio_piece(iv):
    """audio pulito del pezzo, mono 48k float, lunghezza esatta = nframes*1600"""
    parts=split_cfg(iv); fc=[]
    for k,(a,b,_) in enumerate(parts):
        n=round((b-a)*30); d=n/30
        fc.append(f"[0:a]atrim={a:.4f}:{a+d:.4f},asetpts=PTS-STARTPTS,{AF},afade=t=in:d=0.02,afade=t=out:st={d-0.02:.4f}:d=0.02[a{k}]")
    fc.append("".join(f"[a{k}]" for k in range(len(parts)))+f"concat=n={len(parts)}:v=0:a=1[o]")
    p=subprocess.run(['ffmpeg','-v','error','-i',W+'L15.mp4','-filter_complex',";".join(fc),'-map','[o]','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True)
    x=np.frombuffer(p.stdout,np.float32)
    N=nframes(iv)*1600
    if len(x)<N: x=np.pad(x,(0,N-len(x)))
    return x[:N].copy()
def cam_cmd(iv):
    """ffmpeg che sputa i fotogrammi 412x309 rgb del riquadro, nello stesso ordine dell'audio"""
    parts=split_cfg(iv); fc=[]
    for k,(a,b,(x,y)) in enumerate(parts):
        n=round((b-a)*30)
        fc.append(f"[0:v]trim=start={a:.4f},setpts=PTS-STARTPTS,trim=end_frame={n},crop=176:132:{x+4}:{y+3},scale=412:309:flags=lanczos,unsharp=5:5:0.5,eq=contrast=1.04:saturation=1.05,fps=30[v{k}]")
    fc.append("".join(f"[v{k}]" for k in range(len(parts)))+f"concat=n={len(parts)}:v=1:a=0[o]")
    return ['ffmpeg','-v','error','-i',W+'L15.mp4','-filter_complex',";".join(fc),'-map','[o]','-f','rawvideo','-pix_fmt','rgb24','-']
