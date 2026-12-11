import json,re,math
from collections import Counter
T=json.load(open('/work/lez10/trasc.json'));segs=T if isinstance(T,list) else T.get('segmenti',T)
S=json.load(open('/work/lez10/b/pdf_frasi.json'))
stop=set('di a da in con su per tra fra il lo la i gli le un uno una e ed o ma che chi cui non è sono si come del della dei delle dal dalla dai dalle nel nella nei nelle sul sulla al alla ai alle anche quindi quello quella questo questa più molto poi ad ha hanno essere viene vengono può possono ovvero cioè quando dove perché così già solo dunque allora'.split())
def tok(t): return [w[:6] for w in re.findall(r"[a-zà-ú0-9]+",t.lower().replace("'"," ")) if w not in stop and len(w)>2]
docs=[tok(s['testo']) for s in segs]
win=[]
for j in range(len(segs)):
    w=[]
    for k in range(max(0,j-1),min(len(segs),j+3)): w+=docs[k]
    win.append(Counter(w))
df=Counter()
for c in win: df.update(set(c))
N=len(win); idf={w:math.log(N/(1+n)) for w,n in df.items()}
def vec(c): return {w:n*idf.get(w,math.log(N)) for w,n in c.items()}
V=[vec(c) for c in win]
def cos(a,b):
    d=sum(a[w]*b.get(w,0) for w in a); na=math.sqrt(sum(x*x for x in a.values())); nb=math.sqrt(sum(x*x for x in b.values()))
    return d/(na*nb) if na and nb else 0
sim=[]
for s in S:
    q=vec(Counter(tok(s))); sim.append([cos(q,v) for v in V])
thr=0.18
# DP monotono
NEG=-1e9; M=len(S); J=len(segs)
best=[[NEG]*J for _ in range(M)]; arg=[[None]*J for _ in range(M)]
prefmax=[0]*J  # best of previous row up to j with pointer
prev=None
rows=[]
for i in range(M):
    row=[0]*J; ptr=[None]*J
    if i==0:
        for j in range(J): row[j]=max(0,sim[0][j]-thr)  # gain
        rows.append(row); continue
    pass
# usa DP su (i,j): f[i][j]=massimo punteggio con frase i assegnata a j (o saltata = ultimo j valido)
f=[[0]*J for _ in range(M)]; bp=[[0]*J for _ in range(M)]
for i in range(M):
    run=0;rj=0
    for j in range(J):
        # miglior f[i-1][j'] con j'<=j
        if i>0:
            if f[i-1][j]>=run: run=f[i-1][j]; rj=j
        base=run if i>0 else 0
        g=sim[i][j]-thr
        f[i][j]=base+max(g,0) if g>0 else base   # se g<=0 la frase è saltata (stesso base)
        bp[i][j]=rj
# ricostruzione
j=max(range(J),key=lambda j:f[M-1][j]); asg=[None]*M
for i in range(M-1,-1,-1):
    g=sim[i][j]-thr
    pj=bp[i][j]
    if g>0 and (i==0 or f[i][j]>f[i-1][pj]+1e-12): asg[i]=j
    j=pj
out=[]
for i,a in enumerate(asg):
    out.append({'k':i,'seg':a,'t':segs[a]['inizio'] if a is not None else None,'sim':round(sim[i][a],2) if a is not None else None})
json.dump(out,open('/work/lez10/b/align2.json','w'))
print(sum(1 for o in out if o['seg'] is not None),'/',M)
for o in out: print(o['k'],o['seg'],o['t'] and round(o['t']),o['sim'],S[o['k']][:40])
