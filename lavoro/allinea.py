# Frasi del PDF della prof -> tempi nella trascrizione (allineamento monotono)
import json,re,subprocess,difflib
S='/tmp/claude-0/s/241257590435/scratchpad'
pdf=f'{S}/lez/Lezione 7/Lezione 7 - Il costume romano.pdf'
raw=subprocess.run(['pdftotext','-layout',pdf,'-'],capture_output=True,text=True).stdout
raw=raw.split('\f',1)[1].replace('\f','\n')      # salta la pagina di titolo
paras=[];cur=''
for l in raw.split('\n'):
    s=l.strip()
    if not s: continue
    if s.startswith('-'):
        if cur: paras.append(cur)
        cur='§'+s.lstrip('-').strip()
    else: cur=(cur+' '+s).strip()
if cur: paras.append(cur)
big=' '.join(paras)
# frasi
parts=re.split(r'(?=§)',big)
frasi=[]
for p in parts:
    bullet=p.startswith('§'); p=p.lstrip('§').strip()
    if not p: continue
    p=re.sub(r'\s+',' ',p)
    sp=re.split(r'(?<=[.!?])(?<!a\.C\.)(?<!d\.C\.)(?<!a\.C)\s+(?=[A-ZÀ-Ù«L])',p)
    for k,s in enumerate(sp):
        frasi.append({'t':s.strip(),'bullet':bullet and k==0})

import math
def norm(w): return re.sub(r'[^a-zàèéìòù0-9]','',w.lower())
STOP=set('della delle dello degli dalla dalle nella nelle sono viene vengono come anche che con per una uno gli del dei dai nei sul sulla sulle tra fra più molto sua suo suoi sue loro essere questo questa questi queste quello quella ogni tutti tutte altri altre cui poi ciò dove quando durante inoltre stessa stesso'.split())
asr=[]
for sg in json.load(open(f'{S}/w/trasc.json')):
    for t,w in sg['parole']:
        n=norm(w)
        if n: asr.append((t,n))
T=[a[0] for a in asr]; W=[a[1] for a in asr]
import bisect
def toks(t): return [n for n in map(norm,t.split()) if len(n)>3 and n not in STOP]
FT=[toks(f['t']) for f in frasi]
df={}
for ts in FT:
    for w in set(ts): df[w]=df.get(w,0)+1
idf=lambda w: math.log(1+len(frasi)/df.get(w,1))
def eq(a,b):
    if a==b: return True
    if len(a)>=5 and len(b)>=5 and (a[:5]==b[:5] or a[-5:]==b[-5:]): return True
    return len(a)>=5 and len(b)>=5 and difflib.SequenceMatcher(None,a,b).ratio()>0.82

import numpy as np
NA=len(W); NP=sum(len(f['t'].split()) for f in frasi)
rho=NA/NP; print('asr words',NA,'pdf words',NP,'rho',round(rho,2))
step=3
B=list(range(0,NA,step))+[NA]      # candidati confini (indici parola ASR)
Mb=len(B)
# hit cumulativo per frase sugli indici ASR
cums=[]
for i in range(len(frasi)):
    ts=FT[i]; h=np.zeros(NA+1)
    wts={w:idf(w) for w in ts}
    arr=np.zeros(NA)
    for k in range(NA):
        w=W[k]
        for q,wt in wts.items():
            if w==q or eq(q,w): arr[k]=max(arr[k],wt)
    cums.append(np.concatenate([[0],np.cumsum(arr)]))
tots=[sum(idf(w) for w in set(FT[i])) or 1 for i in range(len(frasi))]
NF=len(frasi)
NEG=-1e9
dp=np.full((NF+1,Mb),NEG);bk=np.zeros((NF+1,Mb),dtype=int)
dp[0,0]=0
for i in range(NF):
    nw=len(frasi[i]['t'].split()); exp=max(4,nw*rho)
    for a in range(Mb):
        if dp[i,a]<=NEG/2: continue
        for b in range(a+1,min(Mb,a+1+int(exp*2.5/step)+3)):
            n=B[b]-B[a]
            hit=(cums[i][B[b]]-cums[i][B[a]])/tots[i]
            pen=0.35*abs(np.log((n+1)/(exp+1)))
            v=dp[i,a]+hit-pen
            if v>dp[i+1,b]: dp[i+1,b]=v;bk[i+1,b]=a
# ultimo confine libero: scegli il migliore
b=int(np.argmax(dp[NF])); path=[b]
for i in range(NF,0,-1):
    b=bk[i,b]; path.append(b)
path=path[::-1]
for i,f in enumerate(frasi):
    f['ini']=round(T[B[path[i]]] if B[path[i]]<NA else T[-1],2)
    f['fin']=round(T[min(B[path[i+1]],NA-1)],2)
    f['sc']=round(float((cums[i][B[path[i+1]]]-cums[i][B[path[i]]])/tots[i]),2)
json.dump(frasi,open('frasi.json','w'),ensure_ascii=False,indent=0)
print(NF,'frasi; hit medio',np.mean([f['sc'] for f in frasi]))
