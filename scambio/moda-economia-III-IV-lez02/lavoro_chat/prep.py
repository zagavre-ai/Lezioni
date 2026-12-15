import json, re, unicodedata, numpy as np
def norm(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if unicodedata.category(c)!='Mn')
    return re.sub(r'[^a-z0-9]','',w)
if __name__=="__main__": pass
segs=json.load(open('/tmp/w/trasc.json'))
words=[]   # [t, parola]
for si,s in enumerate(segs):
    cur=None
    for t,p in s['parole']:
        if p.startswith(' ') or cur is None:
            if cur: words.append(cur)
            cur=[t,p.strip(),si]
        else: cur[1]+=p
    if cur: words.append(cur)
for w in words: w.append(norm(w[1]))
words=[w for w in words if w[3]]
json.dump(words,open('words.json','w'),ensure_ascii=False)
print(len(words))
# silenzi da inviluppo
db=np.load('/tmp/w/env.npy'); sil=[]; i=0; n=len(db); th=-35
while i<n:
    if db[i]<th:
        j=i
        while j<n and db[j]<th: j+=1
        if (j-i)*0.02>=0.3: sil.append([round(i*0.02,2),round(j*0.02,2)])
        i=j
    else: i+=1
json.dump(sil,open('sil.json','w'))
print(len(sil), sum(1 for a,b in sil if b-a>1.2), sum(b-a-0.6 for a,b in sil if b-a>1.2))
