import json, re, unicodedata, numpy as np
def norm(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if unicodedata.category(c)!='Mn'); return re.sub(r'[^a-z0-9]','',w)
STOP=set('della delle degli dello nella nelle negli nello sono viene vengono quello quella quelli questa questo queste questi anche come essere ogni alla alle agli allo dalla dalle dagli dallo sulla sulle sugli sullo tutti tutte cioe quindi ovviamente diciamo invece pero perche quando mentre dove oppure inoltre fatto fare fatta hanno avere piu molto solo solitamente generalmente'.split())
T=json.load(open('/home/user/work/trasc/lez16.json')); S=T['segmenti'] if 'segmenti' in T else T
# parole complete con tempo
W=[]
for si,s in enumerate(S):
    cur=None
    for t,tok in s['parole']:
        if tok.startswith(' ') or cur is None:
            if cur: W.append(cur)
            cur=[t,tok.strip(),si]
        else: cur[1]+=tok
    if cur: W.append(cur)
for w in W: w[1]=norm(w[1])
def stems(w): return w[:6]
fr=json.load(open('frasi_slide.json'))
def cw(t): return [stems(norm(x)) for x in re.findall(r"[\w']+",t) if len(norm(x))>=4 and norm(x) not in STOP]
# finestra per segmento: parole dei segmenti i..i+3
segw=[set(stems(w[1]) for w in W if w[2]==i) for i in range(len(S))]
n=len(S); m=len(fr)
sc=np.zeros((m,n))
for j,(pg,t) in enumerate(fr):
    c=cw(t); 
    if not c: continue
    cs=set(c)
    for i in range(n):
        win=set().union(*segw[i:i+4]) if i<n else set()
        sc[j,i]=len(cs&win)/len(cs)
# DP monotono
NEG=-1e9; D=np.full((m,n),NEG); B=np.zeros((m,n),int)
D[0]=sc[0]
for j in range(1,m):
    best=NEG; bi=0
    for i in range(n):
        if D[j-1,i]>best: best=D[j-1,i]; bi=i
        D[j,i]=best+sc[j,i]-0.002*0; B[j,i]=bi
i=int(np.argmax(D[-1])); path=[i]
for j in range(m-1,0,-1): i=B[j,i]; path.append(i)
path=path[::-1]
res=[]
for j,(pg,t) in enumerate(fr):
    s=S[path[j]]; res.append(dict(j=j,pagina=pg,seg=int(path[j]),t=s['inizio'],score=round(float(sc[j,path[j]]),2),testo=t))
json.dump(res,open('allineo.json','w'),ensure_ascii=False,indent=0)
for r in res: print(r['j'],r['pagina'],round(r['t']),r['score'],r['testo'][:60].replace('\n','|'))

# --- stadio 2: ancore e interpolazione
manual={16:671.0,74:None,85:2040.0,101:2405.4,118:2741.7,133:3051.5,140:3107.4,152:3340.1}
# t di "La manica è la componente" dalla parola 'Passiamo' nel seg 235
for t0,tok,si in [(w[0],w[1],w[2]) for w in W]:
    if si==235 and tok.startswith('passiamo'): manual[74]=round(t0+1.9,2)  # 'Passiamo quindi alla manica.' ~ 1,9 s dopo
if manual[74] is None: manual[74]=1778.0
t=[r['t'] for r in res]; anc=[(r['score']>=0.5) for r in res]
for j,v in manual.items(): t[j]=v; anc[j]=True
anc[0]=True; t[0]=min(t[0],11.3)
# monotonia sulle ancore
last=0
for j in range(m):
    if anc[j]:
        if t[j]<last: anc[j]=False
        else: last=t[j]
ia=[j for j in range(m) if anc[j]]
ch=[len(r['testo']) for r in res]
for a,b in zip(ia,ia[1:]+[None]):
    ta=t[a]; tb=t[b] if b is not None else 3671.0
    mid=list(range(a+1,b if b is not None else m))
    if not mid: continue
    tot=sum(ch[k] for k in range(a,(b if b is not None else m)))
    acc=ch[a]
    for k in mid:
        t[k]=round(ta+(tb-ta)*acc/tot,2); acc+=ch[k]
for j,r in enumerate(res): r['t']=t[j]; r['ancora']=bool(anc[j])
json.dump(res,open('allineo.json','w'),ensure_ascii=False,indent=0)
print('ancore',sum(anc),'di',m)
