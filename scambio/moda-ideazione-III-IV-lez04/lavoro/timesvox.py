import json,re,difflib,unicodedata,sys
VT={v['nome']:v['testo'] for v in json.load(open('/tmp/lez/voci/testi_voci.json'))}
def nz(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if not unicodedata.combining(c)); return re.sub(r"[^a-z0-9]",'',w)
rep={}
for n,t in VT.items():
    j=json.load(open(f'tr_{n}.json'))
    W=[]
    for s in j:
        for x in s['parole']:
            if x[1].startswith(' ') or not W: W.append([x[0],x[1].strip()])
            else: W[-1][1]+=x[1]
    A=[]
    for t0,w in W:
        if re.fullmatch(r'\d+',w):
            from num2words import num2words
            for p in num2words(int(w),lang='it').replace('-',' ').split(): A.append((t0,nz(p)))
        else:
            for p in re.split(r"[./]",w):
                if nz(p): A.append((t0,nz(p)))
    sents=re.split(r'(?<=[.?!])\s+',t.strip())
    tw=[]; sidx=[]
    for s in sents:
        sidx.append(len(tw)); tw+= [nz(w) for w in s.split() if nz(w)]
    sm=difflib.SequenceMatcher(None,tw,[a[1] for a in A],autojunk=False)
    mp={}
    for a,b,k in sm.get_matching_blocks():
        for i in range(k): mp[a+i]=b+i
    starts=[]
    for si in sidx:
        c=[mp[i] for i in range(si,min(si+4,len(tw))) if i in mp]
        if c: starts.append(max(A[c[0]][0]-0.12,0))
        else:
            # interpola
            prev=[i for i in mp if i<si]; nxt=[i for i in mp if i>si]
            p=max(prev) if prev else None; q=min(nxt) if nxt else None
            starts.append(A[mp[p]][0] if p is not None else A[mp[q]][0] if q is not None else 0)
    for i in range(1,len(starts)): starts[i]=max(starts[i],starts[i-1]+0.1)
    dif=[(tw[a:b],[x[1] for x in A][c:d]) for tag,a,b,c,d in sm.get_opcodes() if tag!='equal']
    rep[n]=dict(r=round(sm.ratio(),3),starts=[round(x,2) for x in starts],diff=dif,nsent=len(sents))
    json.dump([round(x,3) for x in starts],open(f'{n}.times.json','w'))
    print(n,rep[n]['r'],len(sents),'diff:',dif[:6])
json.dump(rep,open('../rep_voci.json','w'),ensure_ascii=False)
