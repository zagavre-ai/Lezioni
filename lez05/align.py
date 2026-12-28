import json,re,unicodedata,numpy as np
W='/tmp/claude-0/s/191182606196/scratchpad/w/'
segs=json.load(open(W+'trasc.json'))
words=[]
for s in segs:
    cur=None
    for t,w in s['parole']:
        if w.startswith(' ') or cur is None:
            if cur: words.append(tuple(cur))
            cur=[t,w.strip()]
        else: cur[1]+=w
    if cur: words.append(tuple(cur))
def norm(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if unicodedata.category(c)!='Mn')
    return re.sub(r'[^a-z0-9]','',w)
STOP=set('della delle degli nella nelle quello quella sono come anche dalla questo questa quindi molto sulla alla alle agli degli dello dell tutti tutte altre altri essere viene vengono dopo oltre sotto fino ogni delle che per con una uno gli del dei nel nei non piu pur ma'.split())
wn=[norm(w) for t,w in words]
cards=json.load(open('cards.json'))
def stems(txt):
    out=[]
    for tok in re.findall(r"[A-Za-zÀ-ÿ0-9]+",txt):
        n=norm(tok)
        if len(n)>=4 and n not in STOP: out.append(n[:5])
    return out
N=len(words); S=len(cards)
ws=[n[:5] for n in wn]
sc=np.zeros((S,N),np.float32); L=[]
for i,c in enumerate(cards):
    st=stems(c['t']); m=len(set(st)); L.append(max(len(c['t'].split()),1))
    if m==0: continue
    S_=set(st); hit=np.array([1.0 if w in S_ else 0.0 for w in ws],np.float32)
    n=int(L[-1]*1.5)+4
    cs=np.concatenate([[0],np.cumsum(hit)])
    win=cs[np.minimum(np.arange(N)+n,N)]-cs[np.arange(N)]
    # il primo termine della finestra deve essere un colpo (inizio frase credibile)
    sc[i]=np.minimum(win/m,1.0)*(0.7+0.3*hit)
mu=0.0015
dp=np.zeros((S,N),np.float32); bp=np.zeros((S,N),np.int32)
dp[0]=sc[0]
for i in range(1,S):
    f=dp[i-1]; g=np.full(N,-1e9,np.float32); arg=np.zeros(N,np.int32)
    best=-1e9; bi=0
    for p in range(3,N):
        v=f[p-3]
        best-=mu
        if v>best: best=v; bi=p-3
        g[p]=best; arg[p]=bi
    dp[i]=g+sc[i]; bp[i]=arg
p=int(np.argmax(dp[-1])); pos=[p]
for i in range(S-1,0,-1):
    p=int(bp[i][p]); pos.append(p)
pos=pos[::-1]
res=[]
for i,p in enumerate(pos):
    res.append({'i':i,'t':words[p][0],'score':float(sc[i][p]),'w':' '.join(w for _,w in words[p:p+6])})
json.dump(res,open('align.json','w'),ensure_ascii=False,indent=0)
for r in res: print(r['i'],'%d:%05.2f'%(r['t']//60,r['t']%60),'%.2f'%r['score'],cards[r['i']]['t'][:45],'|',r['w'])
