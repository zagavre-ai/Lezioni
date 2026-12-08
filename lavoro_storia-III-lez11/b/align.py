import json,re,os,difflib
def norm(w): return re.sub(r'[^a-z0-9àèéìòù]','',w.lower())
def sentences(text):
    return [s.strip() for s in re.split(r'(?<=[.!?:])\s+',text) if s.strip()]
def starts(name,items,fallback_dur=None):
    """tempo d'inizio (s) di ciascun item (frase di partenza) nella voce NAME, cercando le sue prime 3 parole"""
    f=f'/home/user/w/work/asr/{name}.json'
    if not os.path.exists(f):
        n=sum(len(i.split()) for i in items); d=fallback_dur or n/2.5; t=0;out=[]
        for i in items: out.append(t); t+=d*len(i.split())/n
        return out
    W=json.load(open(f))['parole']; toks=[(t,norm(w)) for t,w in W if norm(w)]
    out=[];pos=0
    for it in items:
        key=[norm(x) for x in it.split()[:3] if norm(x)]
        best=None
        for i in range(pos,len(toks)-len(key)+1):
            sc=sum(difflib.SequenceMatcher(None,key[j],toks[i+j][1]).ratio() for j in range(len(key)))/len(key)
            if sc>0.82: best=i;break
        if best is None:
            out.append(out[-1] if out else 0.0); continue
        out.append(toks[best][0]); pos=best+1
    return out
