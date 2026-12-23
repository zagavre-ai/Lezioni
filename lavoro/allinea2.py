# Frasi del PDF -> tempi (ancore: cambi pagina del video) + DP per pagina
import json,re,subprocess,math,bisect,difflib
import numpy as np
S='/tmp/claude-0/s/241257590435/scratchpad'
pdf=f'{S}/lez/Lezione 7/Lezione 7 - Il costume romano.pdf'
PG=[0,6,171.5,326.5,447,576.5,725.5,894.5,1007.5,1162.5,1308.5,1429,1502,1572.5,1647.5,1711,1797,1864,1960,2081,2226.5,2309.5,2387.5,2441.5,2509.5,2669.1]  # inizio pagina 1..25 (+fine)
raw=subprocess.run(['pdftotext','-layout',pdf,'-'],capture_output=True,text=True).stdout
pages=raw.split('\f')[:25]
blocks=[];cur=None   # blocchi (bullet o paragrafo) con mappa carattere->pagina
def chiudi():
    global cur
    if cur and cur['t'].strip(): blocks.append(cur)
    cur=None
for pi,pt in enumerate(pages):
    if pi==0: continue
    for l in pt.split('\n'):
        s_=l.strip()
        if not s_: continue
        bul=s_.startswith('-')
        if bul: chiudi(); s_=s_.lstrip('-').strip(); cur={'t':'','bullet':True,'pg':[]}
        if cur is None: cur={'t':'','bullet':False,'pg':[]}
        if cur['t']: cur['t']+=' '; cur['pg'].append(pi+1)
        cur['t']+=s_; cur['pg']+= [pi+1]*len(s_)
chiudi()
out=[]
for b_ in blocks:
    t=b_['t']; pg=b_['pg']
    pos=0
    for k,m in enumerate(re.finditer(r'(?<=[.!?])(?<!a\.C\.)(?<!d\.C\.)\s+(?=[A-ZÀ-Ù«])|$',t)):
        s_=t[pos:m.start()]
        if s_.strip():
            out.append({'t':re.sub(r'\s+',' ',s_.strip()),'bullet':b_['bullet'] and pos==0,'p0':pg[min(pos,len(pg)-1)],'p1':pg[min(max(pos,m.start()-1),len(pg)-1)]})
        pos=m.end()
frasi=out
# frasi che finiscono con ':' o ';' ecc restano come sono
def norm(w): return re.sub(r'[^a-zàèéìòù0-9]','',w.lower())
STOP=set('della delle dello degli dalla dalle nella nelle sono viene vengono come anche che con per una uno gli del dei dai nei sul sulla sulle tra fra più molto sua suo suoi sue loro essere questo questa questi queste quello quella ogni tutti tutte altri altre cui poi ciò dove quando durante inoltre stessa stesso'.split())
asr=[]
for sg in json.load(open(f'{S}/w/trasc.json')):
    cur_t=None;cur_w=''
    for t,w in sg['parole']:
        if w.startswith(' ') and cur_w:
            n=norm(cur_w)
            if n: asr.append((cur_t,n))
            cur_w=''
        if not cur_w: cur_t=t
        cur_w+=w
    n=norm(cur_w)
    if n: asr.append((cur_t,n))
T=[a[0] for a in asr]; W=[a[1] for a in asr]; NA=len(W)
def toks(t): return [n for n in map(norm,t.split()) if len(n)>3 and n not in STOP]
FT=[toks(f['t']) for f in frasi]
df={}
for ts in FT:
    for w in set(ts): df[w]=df.get(w,0)+1
NF=len(frasi)
idf=lambda w: math.log(1+NF/df.get(w,1))
def tri(w): w='#'+w+'#'; return {w[i:i+3] for i in range(len(w)-2)}
tc={}
def sim(a,b):
    if a==b: return 1.0
    if len(a)<4 or len(b)<4: return 0.0
    ta=tc.setdefault(a,tri(a)); tb=tc.setdefault(b,tri(b))
    return 2*len(ta&tb)/(len(ta)+len(tb))
# hit per frase su ogni indice asr
cums=[];tots=[]
for i in range(NF):
    qs={w:idf(w) for w in FT[i]}
    arr=np.zeros(NA)
    # indice veloce: parole asr uniche
    for q,wt in qs.items():
        for k,w in enumerate(W):
            if w==q or (abs(len(w)-len(q))<=3 and sim(q,w)>=0.62): arr[k]=max(arr[k],wt)
    cums.append(np.concatenate([[0],np.cumsum(arr)]));tots.append(sum(qs.values()) or 1)
print('hit calcolati')
def asr_idx(t): return bisect.bisect_left(T,t)
# finestre di pagina in indici asr
PI=[asr_idx(t) for t in PG]
step=1
res=[None]*NF
# DP per pagina-chiave: risolvo tutte le frasi insieme con vincoli di finestra
lo=[PI[f["p0"]-1] for f in frasi]; lo[0]=0; hi=[PI[f['p1']] for f in frasi]   # inizio ammesso >=lo ; fine <= hi
# parole pdf per pagina per normalizzare le attese
wp={}
for f in frasi:
    nw=len(f['t'].split()); wp[f['p0']]=wp.get(f['p0'],0)+nw
def rho_p(p): 
    n=PI[p]-PI[p-1]; return n/max(1,wp.get(p,1))
# istante atteso (prior) per frase: posizione proporzionale in caratteri dentro la pagina
exp_t=[0.0]*NF
byp={}
for i,f in enumerate(frasi): byp.setdefault(f['p0'],[]).append(i)
for p,ids in byp.items():
    tot=sum(len(frasi[i]['t']) for i in ids); c=0
    for i in ids:
        exp_t[i]=PG[p-1]+(PG[p]-PG[p-1])*(c/tot); c+=len(frasi[i]['t'])
B=list(range(0,NA,step))+[NA]; Mb=len(B)
dp=np.full((NF+1,Mb),-1e9);bk=np.zeros((NF+1,Mb),dtype=int)
dp[0,0]=0
for i in range(NF):
    f=frasi[i];nw=len(f['t'].split()); exp=max(4,nw*rho_p(f['p0']))
    for a in range(Mb):
        if dp[i,a]<-1e8: continue
        if B[a]<lo[i] or B[a]>hi[i]: continue
        for b in range(a+1,min(Mb,a+1+int(exp*2.2/step)+3)):
            if B[b]>hi[i]+int(0.2*exp) and b>a+1: break
            n=B[b]-B[a]
            hit=(cums[i][B[b]]-cums[i][B[a]])/tots[i]
            pen=0.2*abs(math.log((n+1)/(exp+1)))
            v=dp[i,a]+hit-pen-0.25*abs(T[min(B[a],NA-1)]-exp_t[i])/25.0
            if v>dp[i+1,b]: dp[i+1,b]=v;bk[i+1,b]=a
b=int(np.argmax(dp[NF])); path=[b]
for i in range(NF,0,-1):
    b=bk[i,b]; path.append(b)
path=path[::-1]
for i,f in enumerate(frasi):
    f['ini']=round(T[min(B[path[i]],NA-1)],2); f['fin']=round(T[min(B[path[i+1]],NA-1)],2)
    f['sc']=round(float((cums[i][B[path[i+1]]]-cums[i][B[path[i]]])/tots[i]),2)
json.dump(frasi,open('frasi.json','w'),ensure_ascii=False,indent=0)
print(NF,'frasi; hit medio',np.mean([f['sc'] for f in frasi]))
