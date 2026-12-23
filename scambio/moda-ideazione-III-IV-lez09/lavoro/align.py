import json,re,difflib
raw=json.load(open('units_raw.json'))
# split bullet that holds extra sentence (93)
units=[]
for k,x in raw:
    if k=='b' and 'Le rappresentazioni dimostrano' in x:
        a,b=x.split('Le rappresentazioni dimostrano',1)
        units.append(['b',a.strip()]); units.append(['s','Le rappresentazioni dimostrano'+b])
    else: units.append([k,x])
# group: sentence ending with ':' + following bullets
groups=[];i=0
while i<len(units):
    k,x=units[i]
    if k=='s' and x.endswith(':'):
        bl=[];j=i+1
        while j<len(units) and units[j][0]=='b': bl.append(units[j][1]);j+=1
        groups.append({'intro':x,'items':bl});i=j
    else:
        groups.append({'intro':x,'items':[]});i+=1
trasc=json.load(open('/work/asr/trasc.json'))
W=[]
def norm(w): return re.sub(r"[^a-zàèéìòù0-9]","",w.lower())
for s in trasc:
    cur=None
    for t,w in s['parole']:
        if w.startswith(' ') or cur is None:
            if cur: W.append((cur[0],norm(cur[1])))
            cur=[t,w]
        else: cur[1]+=w
    if cur: W.append((cur[0],norm(cur[1])))
W=[(t,n) for t,n in W if n]
def tok(s): return [n for n in (norm(w) for w in s.split()) if n]
def sim(a,b): return a==b or difflib.SequenceMatcher(None,a,b).ratio()>0.78
pos=0;res=[]
for gi,g in enumerate(groups):
    toks=tok(g['intro'])[:9]
    best=(-1,None)
    for p in range(pos,min(len(W),pos+500)):
        win=[w for _,w in W[p:p+16]]
        sc=0;used=0
        for tk in toks:
            for q in range(used,len(win)):
                if sim(tk,win[q]): sc+=1;used=q+1;break
        sc/=len(toks)
        if sc>best[0]+1e-9: best=(sc,p)
    sc,p=best
    g['score']=round(sc,2); g['t']=W[p][0]; g['wp']=p
    if sc>=0.5: pos=p+3
    res.append(g)
    print(gi,g['score'],round(g['t'],1),g['intro'][:70], '| +%d'%len(g['items']) if g['items'] else '')
json.dump(res,open('groups.json','w'),ensure_ascii=False,indent=1)
