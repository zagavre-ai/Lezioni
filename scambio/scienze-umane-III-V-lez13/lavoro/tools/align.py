import json,re,os,subprocess,difflib,unicodedata
VOX='/home/user/lav/vox'
def norm(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if unicodedata.category(c)!='Mn')
    return re.sub(r"[^a-z0-9]","",w)
def words(t): return [w for w in re.findall(r"[\wÀ-ÿ]+(?:'[\wÀ-ÿ]+)?",t.replace("’","'")) if norm(w)]
def dur(name):
    p=f'{VOX}/{name}.wav'
    if os.path.exists(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
    return None
def trans(name):
    j=f'{VOX}/{name}_tr.json'
    if not os.path.exists(j):
        subprocess.run(['python3','/home/user/Lezioni/kit/tools/trascrivi.py',f'{VOX}/{name}.wav',f'{VOX}/{name}_tr'],check=True,capture_output=True)
    return json.load(open(j))
def segtimes(name,segs,est_rate=14.0):
    """segs: lista di testi consecutivi che compongono la voce. ritorna [(inizio,fine)] per segmento (s), e durata totale"""
    d=dur(name); W=[words(s) for s in segs]; n=sum(map(len,W))
    if d is None:   # segnaposto: stima per caratteri
        tot=sum(len(s) for s in segs); D=tot/est_rate+0.6; t=0.3; out=[]
        for s in segs:
            x=(D-0.9)*len(s)/tot; out.append((round(t,2),round(t+x,2))); t+=x
        return out,D,False
    tr=trans(name); tw=[(float(p[0]),norm(p[1])) for seg in tr for p in seg['parole'] if norm(p[1])]
    vw=[norm(w) for ws in W for w in ws]
    sm=difflib.SequenceMatcher(None,vw,[x[1] for x in tw],autojunk=False); T=[None]*len(vw)
    for a,b,k in sm.get_matching_blocks():
        for i in range(k): T[a+i]=tw[b+i][0]
    # riempi i buchi per interpolazione
    last=0.0
    for i in range(len(T)):
        if T[i] is None:
            j=i
            while j<len(T) and T[j] is None: j+=1
            nxt=T[j] if j<len(T) else d
            T[i]=last+(nxt-last)*(1/(j-i+1)) if False else last
        else: last=T[i]
    out=[];o=0
    for k,ws in enumerate(W):
        a=T[o]; o+=len(ws); b=T[o] if o<len(T) else d
        out.append((round(max(0,a-0.05),2),round(b,2)))
    # la fine di ogni segmento = inizio del successivo
    out=[(out[i][0],out[i+1][0] if i+1<len(out) else d) for i in range(len(out))]
    return out,d,True
