import os, json, subprocess, numpy as np, difflib, re
from PIL import Image
from common import *
FPS=30
def blend_files(a,b,k,n,path):
    A=np.asarray(Image.open(a).convert('RGBA'),dtype=np.float32);Bm=np.asarray(Image.open(b).convert('RGBA'),dtype=np.float32)
    al=(k+1)/(n+1)
    Image.fromarray((A*(1-al)+Bm*al).astype(np.uint8),'RGBA').save(path)
def states_video(states, total, out, alpha=False, fade=0.3, tmp=None):
    """states=[(png, t_start)] ordinati; total=durata. crossfade 'fade' s all'inizio di ogni stato dal secondo in poi. out: .mp4 (opaco) o .mov (alpha)"""
    tmp=tmp or out+'_t'; shutil.rmtree(tmp,ignore_errors=True); os.makedirs(tmp)
    conv=[]
    for i,(png,t) in enumerate(states):
        q=f'{tmp}/s{i}.png'; Image.open(png).convert('RGBA').save(q); conv.append((q,t))
    orig=states; states=conv
    nfr=int(round(total*FPS)); seq=[]  # frame index -> file
    starts=[int(round(t*FPS)) for _,t in states]
    nf=max(1,int(round(fade*FPS)))
    cur=[]
    for i,(png,_) in enumerate(states):
        s=starts[i]; e=starts[i+1] if i+1<len(states) else nfr
        k0=0
        if i>0:
            n=min(nf,e-s)
            for k in range(n):
                p=f'{tmp}/b{i}_{k}.png'; blend_files(states[i-1][0],png,k,n,p); seq.append((p,1))
            k0=n
        if e-s-k0>0: seq.append((png,e-s-k0))
    lst=tmp+'/l.txt'
    with open(lst,'w') as f:
        for p,n in seq: f.write(f"file '{p}'\nduration {n/FPS:.5f}\n")
        f.write(f"file '{seq[-1][0]}'\nduration 0.04\nfile '{seq[-1][0]}'\n")
    if alpha: enc=['-c:v','qtrle','-pix_fmt','argb']
    else: enc=['-c:v','libx264','-preset','ultrafast','-crf','12','-pix_fmt','yuv420p']
    ff(['-f','concat','-safe','0','-i',lst,'-vf','fps=30,format=%s'%('argb' if alpha else 'yuv420p')]+enc+['-frames:v',str(nfr),out])
    shutil.rmtree(tmp,ignore_errors=True)
    return out
def norm(s): return re.findall(r"[a-zà-ú0-9]+",s.lower().replace("'"," "))
def asr_words(wav):
    """parole con tempi dalla trascrizione sherpa"""
    cache=wav+'.asr.json'
    if os.path.exists(cache): return json.load(open(cache))
    sys_path=REPO+'/kit/tools'
    import sys; sys.path.insert(0,sys_path)
    subprocess.run(['python3',REPO+'/kit/tools/trascrivi.py',wav,wav+'.trasc'],check=True,capture_output=True)
    S=json.load(open(wav+'.trasc.json')); W=[]
    for s in S:
        cur=''; t0=None
        for t,p in s['parole']:
            if p.startswith(' ') and cur:
                W.append((t0,cur)); cur=''; t0=None
            if t0 is None: t0=t
            cur+=p.strip() if cur=='' else p
        if cur: W.append((t0,cur))
    json.dump(W,open(cache,'w'))
    return W
def cue_times(script, cues, d, wav=None):
    """tempi (s) dei 'cues' (frasi iniziali) nel testo di una voce. Con la voce reale: allineo con la trascrizione; senza: proporzionale ai caratteri"""
    sw=norm(script)
    pos=[]
    for c in cues:
        cw=norm(c); idx=None
        for i in range(len(sw)-len(cw)+1):
            if sw[i:i+len(cw)]==cw: idx=i;break
        if idx is None: raise ValueError('cue non trovato: '+c)
        pos.append(idx)
    if wav and os.path.exists(wav):
        W=asr_words(wav); aw=[norm(w)[0] if norm(w) else '' for _,w in W]
        sm=difflib.SequenceMatcher(None,sw,aw,autojunk=False)
        mp={}
        for a,b,n in sm.get_matching_blocks():
            for k in range(n): mp[a+k]=W[b+k][0]
        ks=sorted(mp)
        out=[]
        for p in pos:
            if p in mp: out.append(mp[p]); continue
            lo=[k for k in ks if k<p]; hi=[k for k in ks if k>p]
            if lo and hi: a,b=lo[-1],hi[0]; out.append(mp[a]+(mp[b]-mp[a])*(p-a)/(b-a))
            elif hi: out.append(max(0,mp[hi[0]]-0.3*(hi[0]-p)))
            else: out.append(mp[lo[-1]]+0.3*(p-lo[-1]))
        return out
    tot=len(sw)
    return [d*(0.02+0.96*p/tot) for p in pos]
def voice(name, script, vox=B+'/vox'):
    """percorso e durata della voce (vera se c'è, altrimenti segnaposto silenzioso della durata stimata)"""
    f=f'{vox}/{name}.wav'
    if os.path.exists(f): return f, dur(f), True
    os.makedirs(vox+'/_seg',exist_ok=True)
    g=f'{vox}/_seg/{name}.wav'; d=len(script.split())/2.45+0.6
    if not os.path.exists(g): ff(['-f','lavfi','-i','anullsrc=r=48000:cl=mono','-t',f'{d:.2f}','-c:a','pcm_s16le',g])
    return g, d, False
