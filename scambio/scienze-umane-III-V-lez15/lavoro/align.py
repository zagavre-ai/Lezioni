import json,re,difflib,sys
sys.path.insert(0,'.')
from slides_data import P
segs=json.load(open('../segs.json')); cuts=json.load(open('cuts.json'))['cuts']
def cl(t):
    r=t
    for a,b in cuts:
        if t>=b: r-=(b-a)
        elif t>a: r-=(t-a)
    return r
pid={p['id']:p for p in P}
# slide sorgente -> pagine, intervalli (tempo sorgente)
SL=[('sl2',['P1','P2','P3'],[(36.64,232.0)][:0]+[(36.64,135.5),(232,267)]),
    ('sl3',['P4','P5'],[(135.5,232),(267,297.5)]),
    ('sl4',['P6','P7'],[(297.5,347.07)]),
    ('sl5',['P8'],[(347.07,590)]),('sl6',['P9'],[(590,819.5)]),('sl7',['P10','P11'],[(819.5,960.54)]),
    ('sl8',['P12'],[(960.54,1258)]),('sl9',['P13'],[(1258,1477.89)]),
    ('sl10',['P14','P15'],[(1477.89,1678)]),('sl11',['P16'],[(1678,1869.03)])]
def toks(s):
    s=re.sub(r'<[^>]+>','',s.lower()); return [w for w in re.findall(r"[a-zàèéìòù]+",s) if len(w)>=5]
def score(card,seg):
    ct=toks(card); st=toks(seg)
    if not ct: return 0
    n=0
    for w in ct:
        if any(difflib.SequenceMatcher(None,w,v).ratio()>=0.8 for v in st): n+=1
    return n/ (len(ct)**0.5)
KEYS={('P1',0):'universal|nessuna societ|ogni societ',('P1',1):'variet',('P2',0):'monoteis|monoteist|un solo dio',('P2',1):'politeis|politeist|più dei',('P3',0):'animist|animism',('P3',1):'panteis|panteist',
('P4',0):'interesse|discipline|prospettive',('P4',1):'antropolog',('P5',0):'psicolog',('P5',1):'sociolog',
('P6',0):'ultrasensib|ultra sensib|oltre l',('P6',1):'riti|pratiche di vita|culto',('P7',0):'organizzazion|gruppi',('P7',1):'specialist|oggetti sacri|architettur',
('P8',0):'comte|conte|positiv|teolog|etolog',('P8',1):'marx|oppio|alienaz',('P9',0):'durkheim|durca|profano',('P9',1):'weber|leba|calvin|predestin',
('P10',0):'troel|classificazion',('P10',1):'chiesa|vocazione',('P10',2):'setta|settra',('P11',0):'istituzionalizz',
('P12',0):'laicizz|laicit',('P12',1):'globalizz',('P12',2):'secolarizz',('P13',0):'berger|pluralism',('P13',1):'luckm|lukm|invisibil',('P13',2):'ferrarott|fatto in casa',
('D1',0):'credenza|dogmatic',('D1',1):'esperienza|sentimenti',('D1',2):'pratica|prescrizioni',('D2',0):'partecipazion|comunità religiosa',('D2',1):'conoscenza|bagaglio',('D3',0):'amish|yamish|emblematic',('D3',1):'isolat|agricoltur|automobil',('D3',2):'rumspringa|room spring|battezz',('P14',0):'fondamentalismo|fondament',('P14',1):'cristian|reagan|stati uniti|protestant',('P15',0):'islam|shari|corano',
('P16',0):'religion online|rete|digital',('P16',1):'online religion|virtuale',('P16',2):'spiritualit|cyber'}
ev=[];rep=[]
for name,pages,ints in SL:
    cards=[(p,i) for p in pages for i in range(len(pid[p]['c']))]
    for (A,B) in ints:
        ss=[s for s in segs if s['a']>=A-0.3 and s['b']<=B+0.3]
        starts=[];cur=A
        for ci,(p,k) in enumerate(cards):
            pat=re.compile(KEYS[(p,k)])
            lo=cur+(1.0 if ci else 0)
            def hit(j): return len(pat.findall(ss[j]['t'].lower())) if 0<=j<len(ss) else 0
            cand=[s for j,s in enumerate(ss) if s['a']>=lo and (hit(j)>=2 or (hit(j)>=1 and (hit(j+1)+hit(j+2))>=1))]
            if ci==0 and (not cand or cand[0]['a']>A+25): a=A; ok=False
            elif cand: a=cand[0]['a']; ok=True
            else: a=None; ok=False
            starts.append([a,p,k,ok]); 
            if a is not None: cur=a
        # non trovate: interpola
        for i,st in enumerate(starts):
            if st[0] is None:
                lo=starts[i-1][0] if i>0 else A
                nxt=[x[0] for x in starts[i+1:] if x[0] is not None]
                hi=nxt[0] if nxt else B
                st[0]=lo+(hi-lo)/2
        for i in range(1,len(starts)):
            if starts[i][0]<=starts[i-1][0]: starts[i][0]=starts[i-1][0]+0.5
        keep=[]
        for i,st in enumerate(starts):
            nxt=starts[i+1][0] if i+1<len(starts) else B
            if nxt-st[0]>=6 or i==len(starts)-1: keep.append(st)
        starts=keep
        ev.append((A,starts[0][0],starts[0][1],None,True))
        for i,(a,p,k,ok) in enumerate(starts):
            b=starts[i+1][0] if i+1<len(starts) else B
            ev.append((a,b,p,k,ok)); rep.append((name,round(A),p,k,round(a,1),ok))
json.dump([(cl(a),cl(b),p,k) for a,b,p,k,ok in ev],open('eventi.json','w'))
for r in rep: print(r)
