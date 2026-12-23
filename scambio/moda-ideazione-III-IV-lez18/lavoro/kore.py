import re,os,wave,json,subprocess,numpy as np
W='/tmp/claude-0/s/859877325679/scratchpad/w/'
VOX=W+'vox/'
def split_sents(text):
    parts=re.split(r'(?<=[.?!])\s+',text.strip())
    return [p for p in parts if p]
def wav_dur(p):
    return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
def placeholder(name,text):
    p=VOX+name+'.wav'
    if os.path.exists(p): return p
    d=max(2.0,len(text)/14.0)
    subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i',f'anullsrc=r=48000:cl=mono','-t',f'{d:.2f}','-c:a','pcm_s16le',p],check=True)
    open(p+'.placeholder','w').write('1'); return p
def is_placeholder(name): return os.path.exists(VOX+name+'.wav.placeholder')
def silences(path,thr=0.012,minlen=0.16):
    out=subprocess.run(['ffmpeg','-v','error','-i',path,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout
    x=np.frombuffer(out,dtype=np.int16).astype(float)/32768
    fr=160; n=len(x)//fr
    r=np.sqrt((x[:n*fr].reshape(n,fr)**2).mean(1))
    sil=r<thr; res=[];i=0
    while i<n:
        if sil[i]:
            j=i
            while j<n and sil[j]: j+=1
            if (j-i)*0.01>=minlen: res.append((i*0.01,j*0.01))
            i=j
        else: i+=1
    return res,n*0.01
def align(name,text):
    """tempi (t0,t1) di ogni frase del testo nella voce: confini = pause piu' vicine alla proporzione dei caratteri."""
    S=split_sents(text); p=VOX+name+'.wav'; d=wav_dur(p)
    if is_placeholder(name):
        tot=sum(len(s) for s in S);t=0;res=[]
        for s in S:
            l=d*len(s)/tot;res.append((t,t+l*0.96));t+=l
        return res,d
    sil,_=silences(p)
    # voce: inizio = primo suono, fine = ultimo
    first=sil[0][1] if sil and sil[0][0]<0.05 else 0.0
    last=sil[-1][0] if sil and sil[-1][1]>d-0.1 else d
    tot=sum(len(s) for s in S);cum=0;bounds=[first]
    mids=[((a+b)/2,a,b) for a,b in sil if a>first+0.1 and b<last-0.1]
    used=set()
    for s in S[:-1]:
        cum+=len(s);target=first+(last-first)*cum/tot
        cand=[m for m in mids if m[0] not in used]
        if not cand: bounds.append(target);continue
        m=min(cand,key=lambda m:abs(m[0]-target)-0.4*(m[2]-m[1]))
        used.add(m[0]);bounds.append(m[0])
    bounds.append(last)
    bounds=sorted(bounds)
    return [(bounds[i],bounds[i+1]) for i in range(len(S))],d
