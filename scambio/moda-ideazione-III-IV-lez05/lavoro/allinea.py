import json,re,unicodedata,difflib
segs=json.load(open('/home/user/w/trasc.json'))
fr=json.load(open('/home/user/w/pr/frasi.json'))
def norm(w):
    w=unicodedata.normalize('NFD',w.lower());w=''.join(c for c in w if unicodedata.category(c)!='Mn')
    return re.sub(r'[^a-z0-9]','',w)
A=[];  # (word, start, end, segidx)
for si,s in enumerate(segs):
    cur=None
    for t,p in s['parole']:
        if p.startswith(' ') or cur is None:
            if cur: A.append(cur)
            cur=[p.strip(),t,t,si]
        else: cur[0]+=p; cur[2]=t
    if cur:A.append(cur)
A=[a for a in A if norm(a[0])]
P=[];own=[]
for i,s in enumerate(fr):
    for w in s.split():
        n=norm(w)
        if n:P.append(n);own.append(i)
an=[norm(a[0]) for a in A]
sm=difflib.SequenceMatcher(None,an,P,autojunk=False)
first={};last={}
mt=0
for b in [x for x in sm.get_matching_blocks() if x.size>=3]:
    for k in range(b.size):
        ai,pi=b.a+k,b.b+k;it=own[pi];mt+=1
        first.setdefault(it,A[ai][1]);last[it]=A[ai][2]
print('matched',mt,len(P),len(A))
res=[]
for i,s in enumerate(fr):
    res.append({'i':i,'testo':s,'t0':first.get(i),'t1':last.get(i)})
# interpolate missing t0
for i,r in enumerate(res):
    if r['t0'] is None:
        a=next((res[j]['t1'] for j in range(i-1,-1,-1) if res[j]['t1'] is not None),0)
        b=next((res[j]['t0'] for j in range(i+1,len(res)) if res[j]['t0'] is not None),a)
        r['t0']=a+0.01;r['miss']=True
json.dump(res,open('/home/user/w/pr/allineate.json','w'),ensure_ascii=False)
bad=[r for r in res if r.get('miss')]
print('missing',len(bad))
prev=0
for r in res:
    if r['t0']<prev-1:print('non monotona',r['i'],r['t0'],prev,r['testo'][:50])
    prev=max(prev,r['t0'])
for r in res[::12]:print(r['i'],round(r['t0']),r['testo'][:60])
