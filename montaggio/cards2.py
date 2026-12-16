import json, re, math, unicodedata
a=json.load(open('an.json'));W=a['W'];C=json.load(open('cards.json'))
def norm(t):
    t=unicodedata.normalize('NFD',t.lower());t=''.join(c for c in t if unicodedata.category(c)!='Mn')
    return re.findall(r'[a-z0-9]+',t)
st=lambda w:w[:5]
Wn=[(st(norm(w[1])[0]) if norm(w[1]) else '') for w in W]
df={}
for c in C:
    for s in set(st(w) for w in norm(c['testo']) if len(w)>=4): df[s]=df.get(s,0)+1
N=len(C)
idf=lambda s:math.log((N+1)/(df.get(s,0)+0.5))
prev=0;LAST=0
for i,c in enumerate(C):
    S=set(st(w) for w in norm(c['testo']) if len(w)>=4)
    lo=max(prev,0); 
    # finestra di ricerca attorno alla stima precedente: da stima-12 s a stima+12 s
    cand=[k for k,w in enumerate(W) if abs(w[0]-c['t0'])<=14 and k>=prev]
    best=(-1,None)
    for k in cand:
        win=Wn[k:k+16]
        sc=sum(idf(s) for s in S if s in win)
        # penalità lieve per distanza dalla stima
        sc-=0.02*abs(W[k][0]-c['t0'])
        if sc>best[0]:best=(sc,k)
    sc,k=best
    # sposta sulla prima parola che corrisponde
    j=k
    for q in range(k,k+16):
        if Wn[q] in S and idf(Wn[q])>0.8: j=q;break
    c['t1']=float(W[j][0]);c['sc']=round(sc,1)
    prev=j+1
json.dump(C,open('cards2.json','w'),ensure_ascii=False,indent=1)
def at(t,n=9):
    k=min(range(len(W)),key=lambda k:abs(W[k][0]-t));return ' '.join(w[1] for w in W[k:k+n])
for i,c in enumerate(C):print(i,'%d:%04.1f'%(c['t1']//60,c['t1']%60),c['sc'],'|',c['testo'][:34],'=>',at(c['t1']))
