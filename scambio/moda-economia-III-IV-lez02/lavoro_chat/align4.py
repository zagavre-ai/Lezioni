import json, bisect
from difflib import SequenceMatcher
from norm import norm
units=[c['txt'] for c in json.load(open('cards.json'))]; CARDS=json.load(open('cards.json')); words=json.load(open('words.json'))
W=[w[3] for w in words]; T=[w[0] for w in words]
ANCH=[("Il sistema moda è stato",0),("Il Made in Italy rappresenta",492.0),("L'impresa integrata vede",909.4),("Le relazioni del sistema moda",1531.1),("Il settore abbigliamento riguarda",1939.3),("Nel timing della filiera",2349.6),("imprese del fast fashion",2701.0)]
UF=[0,27,52,88,109,131,139]
first=[next(i for i,c in enumerate(CARDS) if c["u"]>=uf) for uf in UF]
print(first)
SW=set('della delle degli dello dell nella nelle negli sulla sulle alla alle agli come sono quale quali anche oltre dalla dalle dagli questo questa questi queste tutti tutte tutto altre altri altro verso presso mente quando poi piu loro suo sua suoi sue ogni solo fino dopo prima tra fra essere ovvero quindi caso'.split())
cache={}
def matches(cw,lo,hi):
    key=(cw,lo,hi)
    if key in cache: return cache[key]
    idx=[i for i in range(lo,hi) if W[i]==cw or (len(cw)>=4 and len(W[i])>=3 and SequenceMatcher(None,cw,W[i]).ratio()>=0.8)]
    cache[key]=idx; return idx
res=[None]*len(units)
for ti,(a,t0) in enumerate(ANCH):
    u0=first[ti]; u1=first[ti+1] if ti+1<len(first) else len(units)
    t1=ANCH[ti+1][1] if ti+1<len(ANCH) else 1e9
    lo=bisect.bisect_left(T,t0-0.5); hi=bisect.bisect_left(T,t1-0.5)
    p=lo
    for ui in range(u0,u1):
        u=units[ui]; t=[norm(w) for w in u.split() if norm(w)]
        c=[w for w in t if len(w)>3 and w not in SW]
        if not c: continue
        M=[matches(cw,lo,hi) for cw in c]; L=max(16,int(len(t)*1.5)); best=(0,None,None)
        for j in range(p,hi-1):
            hit=0; first_m=None
            for ml in M:
                k=bisect.bisect_left(ml,j)
                if k<len(ml) and ml[k]<j+L:
                    hit+=1
                    if first_m is None or ml[k]<first_m: first_m=ml[k]
            sc=hit/len(c)-0.0004*(j-p)
            if sc>best[0]+1e-9: best=(sc,j,first_m)
        if best[1] is not None and best[0]>=0.34:
            res[ui]={'t':T[best[2]],'w':best[2],'score':round(best[0],2)}; p=best[2]+3
    # prima unita del topic = inizio topic se non allineata
    if res[u0] is None: res[u0]={'t':t0,'w':lo,'score':0,'forzata':True}
# interpolazione delle mancanti
for ti in range(len(ANCH)):
    u0=first[ti]; u1=first[ti+1] if ti+1<len(first) else len(units)
    t1=ANCH[ti+1][1] if ti+1<len(ANCH) else T[-1]
    idx=[i for i in range(u0,u1)]
    for i in idx:
        if res[i] is None:
            a=max((k for k in idx if k<i and res[k]),default=None); b=min((k for k in idx if k>i and res[k]),default=None)
            ta=res[a]['t']; tb=res[b]['t'] if b is not None else t1
            ka=a; kb=b if b is not None else u1
            res[i]={'t':round(ta+(tb-ta)*(i-ka)/(kb-ka),1),'interp':True,'score':0}
json.dump({'cards':CARDS,'res':res,'first':first,'anch':ANCH},open('align4.json','w'),ensure_ascii=False)
print('interpolate',sum(1 for r in res if r.get('interp')),'di',len(res))
prev=0
for i,r in enumerate(res):
    if r['t']<prev-0.01: print('NONMON',i,r)
    prev=max(prev,r['t'])
