import json,re,difflib,unicodedata,sys
sys.path.insert(0,'.')
from dati import SCR
segs=json.load(open('../tr/trasc.json'))
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')
W=[]  # (t, parola normalizzata)
for s in segs:
    cur=None
    for t,p in s['parole']:
        if p.startswith(' ') or cur is None:
            if cur: W.append((cur[0],norm(re.sub(r"[^\w']","",cur[1]))))
            cur=[t,p.strip()]
        else: cur[1]+=p
    if cur: W.append((cur[0],norm(re.sub(r"[^\w']","",cur[1]))))
def hits(kws,t0,t1):
    ks=[norm(k) for k in kws]; out=[]
    for t,p in W:
        if t0<=t<=t1 and len(p)>2:
            for k in ks:
                if p==k or (len(k)>5 and difflib.SequenceMatcher(None,p,k).ratio()>=0.82): out.append((t,k)); break
    return out
def card_times(sid,t0,t1):
    sc=SCR[sid]; res=[]; cur=t0
    for kw in sc['kw']:
        h=[(t,k) for t,k in hits(kw,cur,t1)]
        # prima finestra di 12 s con >=2 parole chiave distinte (o 1 se la lista è breve)
        best=None
        for i,(t,k) in enumerate(h):
            ks={k2 for t2,k2 in h if t<=t2<=t+14}
            if len(ks)>=min(2,len(kw)): best=t;break
        res.append(best if best is not None else (h[0][0] if h else None))
        if res[-1] is not None: cur=max(cur,res[-1]-0.5)
    return res
if __name__=='__main__':
    for sid,(a,b) in dict(F1=(112.75,1341.8),F2=(112.75,1341.8),F3=(1341.8,2027),F5=(2033,2261.65),F6=(2033,2261.65),F7=(2261.65,2596),F8=(2261.65,2682.95),S1=(2682.95,3166),S2=(2682.95,3166),I1=(3166,3573.75),I2=(3166,3573.75),G1=(3573.75,3640),G3=(3618,4018),G4=(4018,4277),G5=(4018,4646)).items():
        print(sid,[None if x is None else round(x) for x in card_times(sid,a,b)])
