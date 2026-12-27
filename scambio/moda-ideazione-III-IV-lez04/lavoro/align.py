import re,json,difflib
units=json.load(open('units_raw.json'))
sents=[]  # (text,is_bullet_start)
for u in units:
    # bullet head = text up to first sentence end; split the rest
    parts=re.split(r'(?<=[.?!])\s+(?=[A-ZÀ-Ù«"“L])',u)
    # avoid splitting after single-letter initials
    out=[]
    for p in parts:
        if out and re.search(r'(\b[a-zA-Z]|\bp|\bg|\bf)\.$',out[-1]) and len(out[-1].split()[-1])<=2 and not out[-1].endswith('a.C.'):
            out[-1]+=' '+p
        else: out.append(p)
    for i,p in enumerate(out):
        sents.append({'t':p.strip(),'bul':(i==0 and len(out)>=1 and u is not None and units.index(u) in BUL) if False else None})
json.dump([s['t'] for s in sents],open('sents.json','w'),ensure_ascii=False)
print(len(sents))
tr=json.load(open('/tmp/lez/w/trasc.json'))
def norm(w):
    return re.sub(r'[^0-9a-zàèéìòù]','',w.lower())
tw=[]
for s in tr:
    for t,w in s['parole']:
        n=norm(w)
        if n: tw.append((t,n))
pw=[];pidx=[]
for i,s in enumerate(sents):
    for w in s['t'].split():
        n=norm(w)
        if n: pw.append(n); pidx.append(i)
sm=difflib.SequenceMatcher(None,[x[1] for x in tw],pw,autojunk=False)
m={}  # pdf token index -> transcript time
for a,b,n in sm.get_matching_blocks():
    for k in range(n): m[b+k]=tw[a+k][0]
first={}
for j,i in enumerate(pidx):
    first.setdefault(i,[]).append(j)
res=[]
for i,s in enumerate(sents):
    toks=first[i]; ts=[m[j] for j in toks if j in m]
    # start: first matched among first 6 tokens else None
    st=None
    for j in toks[:8]:
        if j in m: st=m[j];break
    en=None
    for j in reversed(toks[-8:]):
        if j in m: en=m[j];break
    res.append({'i':i,'t':s['t'],'start':st,'end':en,'cov':len(ts)/len(toks)})
json.dump(res,open('align.json','w'),ensure_ascii=False,indent=0)
for r in res: print(r['i'],r['start'],r['end'],round(r['cov'],2),r['t'][:60])
