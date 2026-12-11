import json,re,difflib,unicodedata
d=json.load(open('trasc.json'))
W=[]  # (t, word)
for s in d:
    cur=None
    for t,tok in s['parole']:
        if tok.startswith(' ') or cur is None:
            if cur: W.append(cur)
            cur=[t,tok.strip()]
        else: cur[1]+=tok
    if cur: W.append(cur)
def norm(x):
    x=unicodedata.normalize('NFD',x.lower());x=''.join(c for c in x if unicodedata.category(c)!='Mn')
    return re.sub(r'[^a-z0-9]','',x)
txt=open('raw.txt').read()
txt=txt.split('Fibre artificiali\n',1)[1]
paras=[]
cur=''
for line in txt.split('\n'):
    line=line.strip()
    if not line: continue
    if line.startswith('- ') or line.startswith('•'):
        if cur: paras.append(cur)
        cur=line[2:].strip() ;paras.append(cur); cur=''; continue
    cur+=(' ' if cur else '')+line
if cur: paras.append(cur)
sents=[]
for p in paras:
    for s in re.split(r'(?<=[.!?])\s+(?=[A-ZÈÉÀ"«(0-9])',p):
        if len(s.split())>=3: sents.append(s.strip())
print(len(sents),'frasi PDF')
nw=[norm(w[1]) for w in W]
ptr=0;out=[]
for i,s in enumerate(sents):
    ws=[norm(x) for x in s.split()][:7]
    best=(0,None)
    for j in range(ptr,min(len(W)-1,ptr+700)):
        seg=nw[j:j+len(ws)]
        r=difflib.SequenceMatcher(None,ws,seg).ratio()
        if r>best[0]: best=(r,j)
        if r>0.85: break
    if best[0]>=0.5:
        out.append({'i':i,'t':W[best[1]][0],'r':round(best[0],2),'s':s}); ptr=best[1]+3
    else: out.append({'i':i,'t':None,'r':round(best[0],2),'s':s})
json.dump(out,open('align.json','w'),ensure_ascii=False,indent=0)
json.dump(W,open('words.json','w'))
m=[o for o in out if o['t'] is not None]
print(len(m),'allineate; mancanti',len(out)-len(m))
for o in out[::8]: print(o['i'],o['t'],o['r'],o['s'][:70])
