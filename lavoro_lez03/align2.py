import json, re, unicodedata, numpy as np
U=json.load(open('units.json'))
S=json.load(open('../tr/trasc.json'))
def norm(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if unicodedata.category(c)!='Mn')
    return re.sub(r'[^a-z0-9]','',w)
TW=[]  # (t, norm, segidx)
for si,s in enumerate(S):
    cur=None
    for t,w in s['parole']:
        if w.startswith(' ') or cur is None:
            if cur: TW.append((cur[0],norm(cur[1]),si))
            cur=[t,w]
        else: cur[1]+=w
    if cur: TW.append((cur[0],norm(cur[1]),si))
TW=[x for x in TW if x[1]]
tn=[x[1] for x in TW]; tt=np.array([x[0] for x in TW])
N=len(tn)
STOP=set('il lo la le i gli un una di a da in con su per tra fra e ed o che del dello della dei degli delle al allo alla ai agli alle dal dalla nel nella nei nelle sul sulla non si ha e ma poi anche come quando quindi'.split())
def key(w): return w[:5]
tkeys=[key(w) for w in tn]
res=[]
prev=0
for ui,u in enumerate(U):
    uw=[norm(w) for w in u.split()]; uw=[w for w in uw if w and w not in STOP and len(w)>2]
    if not uw: res.append(None); continue
    ks=set(key(w) for w in uw)
    hit=np.array([1.0 if k in ks else 0.0 for k in tkeys])
    L=int(max(8,len(uw)*1.9))
    cs=np.concatenate([[0],np.cumsum(hit)])
    sc=(cs[L:]-cs[:-L])/max(1,len(ks))   # fraction of unit keys found in window (approx)
    lo=max(0,prev-25); hi=min(len(sc),prev+900)
    seg=sc[lo:hi]
    # first position reaching >=0.85*max to find start
    m=seg.max(); idx=np.argmax(seg>=m*0.92)+lo
    # refine start: first word in window that is a key of unit
    j=idx
    while j<idx+L and tkeys[j] not in ks: j+=1
    res.append((ui,j,float(m)))
    if m>0.45: prev=j
out=[]
for r,u in zip(res,U):
    if r is None: out.append(None); continue
    ui,j,m=r
    out.append({'u':ui,'t':float(tt[j]),'score':round(m,2),'w':int(j)})
json.dump(out,open('al.json','w'))
for r in out:
    print(r['u'],'%.1f'%r['t'],r['score'],U[r['u']][:60])
