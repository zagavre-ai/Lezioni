import json,os,subprocess,re,unicodedata,difflib
from common import W
VOXDIR=W+'/vox'; PH=W+'/vox_ph'
os.makedirs(VOXDIR,exist_ok=True);os.makedirs(PH,exist_ok=True)
TEXTS=json.load(open(W+'/testi_voci.json'))
def dur_(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
def est(txt): return max(1.2,len(txt)/14.5)
def silence(path,d):
    subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i','anullsrc=r=48000:cl=mono','-t',f'{d:.3f}','-c:a','pcm_s16le',path],check=True)
nm=lambda w:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',w.lower()).encode('ascii','ignore').decode())
def get(name):
    """-> dict(wav,dur,sents=[(t0,t1)],real=bool,asr=[(t,parola)])"""
    sents=TEXTS[name]; p=f'{VOXDIR}/{name}.wav'
    if os.path.exists(p):
        c=f'{VOXDIR}/{name}.seg.json'
        if not os.path.exists(c):
            import asrlib
            ap=p.replace('.wav','.asr.json')
            if not os.path.exists(ap): json.dump(asrlib.words(p),open(ap,'w'),ensure_ascii=False)
            A=json.load(open(ap)); D=dur_(p)
            import numpy as np
            x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)/32768
            w=320; r=np.sqrt(np.convolve(x**2,np.ones(w)/w,'same'))[::w]; db=20*np.log10(r+1e-9)
            q=db<-42;gaps=[];i=0
            while i<len(q):
                if q[i]:
                    j=i
                    while j<len(q) and q[j]: j+=1
                    gaps.append((i*0.02,j*0.02)); i=j
                else: i+=1
            speech0=next((i*0.02 for i in range(len(q)) if not q[i]),0.0)
            speech1=next((i*0.02 for i in range(len(q)-1,-1,-1) if not q[i]),D)
            inner=[g for g in gaps if g[0]>speech0+0.2 and g[1]<speech1-0.1 and g[1]-g[0]>=0.18]
            tot=sum(len(s_) for s_ in sents); cum=0; bounds=[]; lastb=speech0
            for k in range(len(sents)-1):
                cum+=len(sents[k]); exp=speech0+(speech1-speech0)*cum/tot
                cand=[g for g in inner if g[0]>lastb+0.3 and abs((g[0]+g[1])/2-exp)<4.0]
                g=min(cand,key=lambda g:abs((g[0]+g[1])/2-exp)-0.8*(g[1]-g[0])) if cand else (exp,exp+0.1)
                bounds.append(g); lastb=g[1]
            starts=[speech0]+[g[1] for g in bounds]
            ts=[]
            for k,t0 in enumerate(starts):
                t1=bounds[k][0] if k<len(bounds) else speech1
                ts.append((max(0,t0-0.05),t1+0.05))
            json.dump(dict(dur=D,sents=ts,asr=A),open(c,'w'))
        j=json.load(open(c)); return dict(wav=p,dur=j['dur'],sents=[tuple(x) for x in j['sents']],real=True,asr=j['asr'])
    t=0.3;ts=[]
    for s in sents:
        d=est(s); ts.append((t,t+d)); t+=d+0.6
    D=t; pp=f'{PH}/{name}.wav'
    if not os.path.exists(pp): silence(pp,D)
    return dict(wav=pp,dur=D,sents=ts,real=False,asr=[])
def wordsplit(name,i,nwords):
    v=get(name); t0,t1=v['sents'][i]; s=TEXTS[name][i]; ws=s.split()
    if nwords<=0: return t0
    if v['real'] and v['asr']:
        A=[(t,w) for t,w in v['asr'] if t>=t0-0.1 and t<=t1+0.2]
        if len(A)>nwords: return A[nwords][0]
    k=len(' '.join(ws[:nwords]))/max(1,len(s)); return t0+(t1-t0)*k
