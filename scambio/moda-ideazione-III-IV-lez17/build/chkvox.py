import json,re,difflib,subprocess,numpy as np,sys
from contenuti import VOCI
from vox import norm,parole
import glob
for n in VOCI:
    if n=='VERIFICA': continue
    W=[norm(w) for t,w in parole(n)]; R=[norm(x) for x in VOCI[n].split()]
    R=[r for r in R if r]
    sm=difflib.SequenceMatcher(None,R,W,autojunk=False)
    diff=[(R[a:b],W[c:d]) for op,a,b,c,d in sm.get_opcodes() if op!='equal']
    raw=subprocess.run(['ffmpeg','-v','error','-i',f'/work/vox/{n}.wav','-f','f32le','-ac','1','-ar','48000','-'],capture_output=True).stdout
    x=np.frombuffer(raw,np.float32); e=np.abs(x[-2400:]).max(); s=np.abs(x[:2400]).max()
    print(f'== {n} sim={sm.ratio():.3f} fine={e:.3f} inizio={s:.3f} dur={len(x)/48000:.1f}')
    for d in diff[:12]: print('   ',' '.join(d[0]),'->',' '.join(d[1]))
