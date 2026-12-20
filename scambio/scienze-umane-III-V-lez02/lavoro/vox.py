# -*- coding: utf-8 -*-
from common import *
import asr,difflib
def vpath(name):
    p=VOX+'/%s.wav'%name
    r=VOX+'/%s_R2.wav'%name
    return r if os.path.exists(r) else (p if os.path.exists(p) else None)
def words_of(text): return [w for w in asr.norm(text).split()]
def est(text): return len(text.split())/2.55+0.3
def asr_json(name):
    p=vpath(name); j=OUT+'/vasr/%s_%s.json'%(name,int(os.path.getmtime(p)))
    os.makedirs(OUT+'/vasr',exist_ok=True)
    if not os.path.exists(j):
        sh(['python3',KIT+'/tools/trascrivi.py',p,j[:-5]])
    return json.load(open(j))
def asr_words(name):
    d=asr_json(name); out=[]
    for seg in d:
        for t,w in seg['parole']:
            if w.startswith(' ') or not out or out[-1][2]!=seg['inizio']:
                pass
        cur=None
        for t,w in seg['parole']:
            if w.startswith(' ') or cur is None:
                if cur: out.append(cur)
                cur=[t,w.strip()]
            else: cur[1]+=w
        if cur: out.append(cur)
    # normalizza
    res=[]
    for t,w in out:
        for x in asr.norm(w).split(): res.append((t,x))
    return res
def voice_info(name,segs):
    """ritorna (durata, [inizio di ogni segmento]) ; usa ASR se la voce c'è, altrimenti stima"""
    p=vpath(name)
    if not p:
        t=0.0;st=[]
        for s in segs: st.append(t); t+=len(s.split())/2.55
        return t+0.3,st,False
    d=dur(p); ew=[];idx=[]
    for i,s in enumerate(segs):
        for w in words_of(s): ew.append(w); idx.append(i)
    aw=asr_words(name)
    sm=difflib.SequenceMatcher(None,ew,[w for _,w in aw],autojunk=False)
    tm=[None]*len(ew)
    for a,b,n in sm.get_matching_blocks():
        for k in range(n): tm[a+k]=aw[b+k][0]
    # interpola
    last=0.0
    for k in range(len(tm)):
        if tm[k] is None:
            j=k
            while j<len(tm) and tm[j] is None: j+=1
            nxt=tm[j] if j<len(tm) else d
            for q in range(k,j): tm[q]=last+(nxt-last)*(q-k+1)/(j-k+1)
        last=tm[k]
    st=[]
    for i in range(len(segs)):
        ks=[k for k in range(len(ew)) if idx[k]==i]
        st.append(max(0.0,tm[ks[0]]-0.12) if ks else (st[-1] if st else 0))
    return d,st,True
def norm_voice(name,out):
    """normalizza la voce a -16 LUFS circa, 48k stereo wav"""
    p=vpath(name)
    if not p: return None
    if os.path.exists(out) and os.path.getmtime(out)>os.path.getmtime(p): return out
    ff(['-i',p,'-af','loudnorm=I=-16:TP=-2:LRA=7,aresample=48000,afade=t=in:d=0.03,areverse,afade=t=in:d=0.03,areverse','-ac','2','-c:a','pcm_s16le',out]); return out
