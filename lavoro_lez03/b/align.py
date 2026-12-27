import json,re,unicodedata
W='/home/user/work/'
def norm(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9]','',w)
# transcript words
segs=json.load(open(W+'trasc.json'))
words=[]  # (t, word, segidx)
for si,s in enumerate(segs):
    cur=None
    for t,p in s['parole']:
        if p.startswith(' ') or cur is None:
            if cur: words.append(cur)
            cur=[t,p.strip(),si]
        else: cur[1]+=p
    if cur: words.append(cur)
tw=[norm(w[1]) for w in words]
# pdf sentences
txt=open(W+'pdf.txt').read()
pages=re.split(r'\n=== p(\d+) imgs=\d+\n',txt)[1:]
sents=[]
for i in range(0,len(pages),2):
    pg=int(pages[i]); body=pages[i+1]
    body=re.sub(r'\n\s*-\s+',' \n• ',body)
    body=body.replace('\n',' ')
    for part in re.split(r'(?<=[\.\:;])\s+(?=[A-Z•«])',body):
        part=part.strip()
        if len(part)>12: sents.append((pg,part))
json.dump(sents,open(W+'b/sents.json','w'),ensure_ascii=False)
res=[];cur=0
for pg,s in sents:
    st=[norm(x) for x in s.replace('•',' ').split() if norm(x)]
    if len(st)<3: res.append(None);continue
    key=st[:6]; best=(0,None)
    for j in range(cur,min(len(tw),cur+500)):
        sc=0;k=j
        for q in key:
            for d in range(0,5):
                if k+d<len(tw) and tw[k+d]==q: sc+=1;k=k+d+1;break
        sc2=sc-0.002*(j-cur)
        if sc2>best[0]: best=(sc2,j)
    if best[0]>=3 or (best[0]>=2 and len(st)<=5):
        j=best[1]; res.append((pg,j,words[j][0])); cur=j+1
    else: res.append(None)
out=[]
for (pg,s),r in zip(sents,res):
    out.append({'pg':pg,'txt':s,'t':None if r is None else round(r[2],2),'j':None if r is None else r[1]})
json.dump({'words':words,'sents':out},open(W+'b/align.json','w'),ensure_ascii=False)
m=sum(1 for o in out if o['t'] is not None)
print(len(out),'frasi, allineate',m)
for o in out:
    print(o['pg'],o['t'],o['txt'][:70])
