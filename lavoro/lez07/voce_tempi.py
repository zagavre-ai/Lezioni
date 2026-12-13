# tempi di inizio di ogni frase di ogni voce Kore (allineamento parole trascrizione / testo)
import json,re,unicodedata,difflib,subprocess
T=json.load(open('/work/dati/testi_voci.json'))
def norm(w):
    w=unicodedata.normalize('NFD',w.lower());w=''.join(c for c in w if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9]','',w)
def dur(n):
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'/work/vox/{n}.wav']))
def tempi(n):
    d=json.load(open(f'/work/vt/{n}.json'));segs=d['segmenti'] if 'segmenti' in d else d
    W=[]  # parole intere: (inizio, ultimo_token_t, testo)
    for sg in segs:
        for t,w in sg['parole']:
            if w.startswith(' ') or not W or W[-1][3]!=sg['inizio']: W.append([t,t,w,sg['inizio']])
            else: W[-1][1]=t;W[-1][2]+=w
    A=[(a,norm(w)) for a,b,w,_ in W if norm(w)]
    D=dur(n);fr=T[n];nf=len(fr)
    # candidati: inizio parola dopo una pausa >=0.25 s (o dopo la fine di un segmento)
    cand=[A[0][0]]
    for p,q in zip(W,W[1:]):
        if q[0]-p[1]>=0.3 or q[3]!=p[3]: cand.append(q[0])
    pause=set(cand);cand=sorted(set(cand)|{a for a,_ in A})
    # ancoraggi forti: prima parola della frase riconosciuta
    S=[];idx=[]
    for i,f in enumerate(fr):
        for w in re.findall(r"[^\s]+",f):
            w2=norm(w)
            if w2: S.append(w2);idx.append(i)
    sm=difflib.SequenceMatcher(None,[w for _,w in A],S,autojunk=False)
    anc={}
    for a,b,l in sm.get_matching_blocks():
        for k in range(l): anc[b+k]=A[a+k][0]
    first={}
    for k,i in enumerate(idx): first.setdefault(i,k)
    ch=[len(f) for f in fr];tot=sum(ch);cum=[sum(ch[:i]) for i in range(nf)]
    t0=A[0][0];t1=A[-1][0]+0.4
    pred=[t0+(t1-t0)*c/tot for c in cum]
    m=len(cand);INF=1e9
    cost=[[0]*m for _ in range(nf)]
    for i in range(nf):
        for j in range(m):
            c=abs(cand[j]-pred[i])*1.0+(0 if cand[j] in pause else 1.2)
            if first[i] in anc: c=min(c,abs(cand[j]-anc[first[i]])*0.2+ (0 if abs(cand[j]-anc[first[i]])<0.3 else 4))
            cost[i][j]=c
    dp=[[INF]*m for _ in range(nf)];bk=[[0]*m for _ in range(nf)]
    dp[0][0]=0
    for j in range(1,m): dp[0][j]=INF
    for i in range(1,nf):
        best=INF;bj=0
        for j in range(m):
            # miglior j' < j
            if j>0 and dp[i-1][j-1]<best: best=dp[i-1][j-1];bj=j-1
            if best<INF: dp[i][j]=best+cost[i][j];bk[i][j]=bj
    j=min(range(m),key=lambda j:dp[nf-1][j]);st=[0]*nf
    for i in range(nf-1,-1,-1):
        st[i]=cand[j];j=bk[i][j]
    st[0]=min(st[0],0.3)
    return D,[round(x,2) for x in st]
if __name__=='__main__':
    import sys
    R={}
    for n in T:
        D,s=tempi(n);R[n]={'dur':D,'inizi':s}
        print(n,round(D,1),s)
    json.dump(R,open('/work/dati/vt.json','w'))
