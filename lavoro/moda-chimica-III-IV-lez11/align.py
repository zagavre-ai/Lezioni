import json,re,unicodedata,difflib
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    return re.sub(r'[^a-z0-9 ]+',' ',s)
d=json.load(open('trasc.json'))
W=[]  # (t, word)
for seg in d:
    cur=None
    for t,p in seg['parole']:
        if p.startswith(' ') or cur is None:
            if cur: W.append(cur)
            cur=[t,p.strip()]
        else: cur[1]+=p
    if cur: W.append(cur)
W=[(t,norm(w).strip()) for t,w in W if norm(w).strip()]
S=json.load(open('sents_raw.json'))
plain=lambda s:s.replace('⟦','').replace('⟧','')
res=[];last=0
for i,s in enumerate(S):
    sw=norm(plain(s)).split()
    key=' '.join(sw[:7])
    best=(-1,last)
    for p in range(last,min(len(W),last+400)):
        win=' '.join(w for _,w in W[p:p+8])
        sc=difflib.SequenceMatcher(None,key,win).ratio()
        sc-= (p-last)*0.0004
        if sc>best[0]: best=(sc,p)
    sc,p=best
    res.append({'i':i,'t':W[p][0],'score':round(sc,2),'asr':' '.join(w for _,w in W[p:p+7])})
    last=p+1
json.dump(res,open('align.json','w'))
for r in res: print(r['i'],round(r['t'],1),r['score'],'|',plain(S[r['i']])[:45],'|',r['asr'])
