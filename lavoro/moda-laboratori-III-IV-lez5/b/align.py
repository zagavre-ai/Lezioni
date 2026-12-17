import json,re,numpy as np,unicodedata
W='/tmp/claude-0/s/954032300264/scratchpad/lez5/'
tr=json.load(open(W+'L5_tr.json'))
words=[]  # (t_start,t_end,word)
for seg in tr:
    cur=None
    toks=seg['parole']
    for i,(t,tok) in enumerate(toks):
        if tok.startswith(' ') or cur is None:
            if cur: words.append(cur)
            cur=[t,t,tok.strip()]
        else:
            cur[2]+=tok; cur[1]=t
    if cur: words.append(cur)
    words[-1].append(seg['fine'])  # fine segmento
words=[w for w in words]
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    return re.sub(r'[^a-z0-9]','',s)
STOP=set('il lo la i gli le un una di a da in con su per tra fra e ed o che si non e del della dei delle dello al alla ai alle nel nella nei nelle sul sulla come piu anche ma se sono'.split())
def toks(s): 
    s=s.replace('**','')
    return [norm(w) for w in re.split(r'\s+',s) if norm(w) and norm(w) not in STOP]
tw=[norm(w[2]) for w in words]
items=json.load(open(W+'b/items.json'))
fr=[i for i in items if i['k']=='f']
N=len(fr); C=len(words)
def stem(x): return x[:5]
tws=[stem(x) for x in tw]
S=np.zeros((N,C))
for i,f in enumerate(fr):
    ft=[stem(x) for x in toks(f['t'])]
    if not ft: continue
    L=int(len(ft)*1.5)+6
    fs=set(ft)
    hit=np.array([1.0 if x in fs else 0.0 for x in tws])
    cs=np.concatenate([[0],np.cumsum(hit)])
    for p in range(C):
        e=min(C,p+L); S[i,p]=(cs[e]-cs[p])/len(ft)
    # penalizza inizi: la prima parola della frase dovrebbe stare nella finestra iniziale
json.dump({'S':S.tolist()},open(W+'b/S.json','w'))
# DP monotono con salto: F[i][p]=S[i][p]+max_{p'<=p}F[i-1][p'] ; frasi non lette -> score basso e ok
F=np.zeros((N,C)); B=np.zeros((N,C),dtype=int)
for i in range(N):
    if i==0: F[0]=S[0]; continue
    pm=np.maximum.accumulate(F[i-1]); arg=np.zeros(C,dtype=int)
    best=0
    for p in range(C):
        if F[i-1][p]>=F[i-1][best]: best=p
        arg[p]=best
    F[i]=S[i]+pm; B[i]=arg
p=int(np.argmax(F[-1])); pos=[0]*N
for i in range(N-1,-1,-1):
    pos[i]=p; p=B[i][p] if i>0 else p
res=[]
for i,f in enumerate(fr):
    p=pos[i]; ft=set(stem(x) for x in toks(f['t']))
    for q in range(p,min(C,p+10)):
        if tws[q] in ft: p=q; break
    q2=p
    for q in range(p,min(C,p+int(len(ft)*1.5)+6)):
        if tws[q] in ft: q2=q
    res.append({'t1':words[q2][1]+0.45,'i':i,'p':f['p'],'t':f['t'],'bullet':f['bullet'],'w':int(p),'t0':words[p][0],'score':round(float(S[i][p]),2)})
json.dump({'words':words,'res':res},open(W+'b/aligned.json','w'),ensure_ascii=False)
low=[r for r in res if r['score']<0.35]
print(N,'basso',len(low))
for r in res[:40]: print(r['i'],r['p'],round(r['t0'],1),r['score'],r['t'][:60])
