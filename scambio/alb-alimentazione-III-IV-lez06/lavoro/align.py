import json, re, unicodedata, numpy as np
S='/tmp/claude-0/s/579334707190/scratchpad/'
segs=json.load(open(S+'w/trasc.json'))
cards=json.load(open('cards_raw.json'))
def norm(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if unicodedata.category(c)!='Mn')
    return re.sub(r'[^a-z0-9]','',w)
# parole intere con tempo
W=[]  # (t, word, segidx)
for si,s in enumerate(segs):
    cur=None
    for t,p in s['parole']:
        if p.startswith(' ') or cur is None:
            if cur: W.append(cur)
            cur=[t,p.strip(),si]
        else: cur[1]+=p
    if cur: W.append(cur)
stop=set('della delle degli dello dell nella nelle sono come anche loro essere questo questa questi queste quindi invece molto dalla dallo dagli dalle tutti tutte altre altri altra nell sull sulla delle'.split())
st=lambda w: norm(w)[:5]
tw=[st(w[1]) if len(norm(w[1]))>=4 and norm(w[1]) not in stop else '' for w in W]
N=len(W)
def cardstems(c):
    ws=[norm(x) for x in re.findall(r"[\wàèéìòù]+",c)]
    return [x[:5] for x in ws if len(x)>=4 and x not in stop]
sc=np.zeros((len(cards),N)); 
for i,c in enumerate(cards):
    ss=set(cardstems(c)); n=max(1,len(ss)); L=max(14,int(1.5*len(c.split())))
    hit=np.array([1.0 if t in ss else 0.0 for t in tw])
    cs=np.concatenate([[0],np.cumsum(hit)])
    win=np.array([cs[min(N,j+L)]-cs[j] for j in range(N)])/n
    head=np.array([cs[min(N,j+10)]-cs[j] for j in range(N)])/min(n,5)
    sc[i]=win+0.7*np.minimum(head,1)
# DP monotono
M=len(cards); best=np.full((M,N),-1e9); arg=np.zeros((M,N),int)
best[0]=sc[0]
for i in range(1,M):
    pm=np.maximum.accumulate(best[i-1]); pa=np.zeros(N,int)
    # indice dell'argmax prefisso
    idx=np.arange(N); am=np.where(best[i-1]==pm,idx,0); am=np.maximum.accumulate(am)
    shifted=np.concatenate([[-1e9],pm[:-1]]); sa=np.concatenate([[0],am[:-1]])
    best[i]=sc[i]+shifted; arg[i]=sa
j=int(np.argmax(best[-1])); pos=[j]
for i in range(M-1,0,-1):
    j=int(arg[i][j]); pos.append(j)
pos=pos[::-1]
res=[]
for i,(c,j) in enumerate(zip(cards,pos)):
    res.append({'i':i,'testo':c,'t':round(W[j][0],2),'seg':W[j][2],'score':round(float(sc[i][j]),2),'ascolto':' '.join(w[1] for w in W[j:j+9])})
json.dump(res,open('cards_align.json','w'),ensure_ascii=False,indent=0)
for r in res[:40]: print(r['i'],r['t'],r['score'],'|',r['testo'][:50],'|',r['ascolto'][:50])
print('low',[ (r['i'],r['score']) for r in res if r['score']<1.0])

# raffinamento locale
for r in res:
    c=r['testo']; ss=cardstems(c)[:4]
    if len(ss)<2: continue
    j=[k for k,w in enumerate(W) if abs(w[0]-r['t'])<0.01][0]
    best=None
    for k in range(max(0,j-40),min(N,j+40)):
        win=tw[k:k+8]
        hits=len(set(ss)&set(win))
        if hits>=min(3,len(ss)) or (len(ss)<3 and hits>=2):
            best=k; break
    if best is not None and tw[best] in ss:
        r['t']=round(W[best][0],2); r['raff']=True
# monotonia
last=0
for r in res:
    if r['t']<last: r['t']=last
    last=r['t']
json.dump(res,open('cards_align.json','w'),ensure_ascii=False,indent=0)
print('raffinati',sum(1 for r in res if r.get('raff')))
