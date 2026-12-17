import json,re,unicodedata,numpy as np
from pdfcards import items
STOP=set("di a da in con su per tra fra il lo la le gli i un una uno e ed o che chi cui non è come si ma anche del della dei delle dello degli al alla alle ai agli allo nel nella nei nelle sul sulla sui sono può possono più molto dove quando quindi dal dalla dai dalle essere ha hanno ad se questo questa questi queste loro suo sua suoi sue ogni solo sia già poi cosa cose così".split())
def norm(w):
    w=unicodedata.normalize('NFD',w.lower());w=''.join(c for c in w if unicodedata.category(c)!='Mn')
    return re.sub(r'[^a-z0-9]','',w)
def toks(s):
    return [t for t in (norm(w) for w in s.split()) if t and t not in STOP and len(t)>2]
def match(a,b):
    if a==b: return True
    if len(a)>=5 and len(b)>=5 and a[:5]==b[:5]: return True
    return False
def cards():
    R=items()
    # unisci lead-in (':') col successivo; spezza lunghi per ';'
    out=[];i=0
    R=[r for r in R]
    # titolo
    R[0]=R[0].split('Il materiale',1)[1] if False else R[0]
    for r in R:
        r=r.lstrip('- ').strip()
        out.append(r)
    res=[];k=0
    while k<len(out):
        r=out[k]
        if r.endswith(':') and k+1<len(out) and len(r)<110:
            r=r+' '+out[k+1];k+=2
        else:k+=1
        # spezza
        if len(r)>260 and ';' in r:
            parts=[p.strip() for p in r.split(';') if p.strip()]
            cur=''
            for p in parts:
                if cur and len(cur)+len(p)>230: res.append(cur.rstrip('; ')+('.' if not cur.rstrip().endswith('.') else ''));cur=p
                else: cur=(cur+'; '+p) if cur else p
            if cur:res.append(cur)
        else: res.append(r)
    res[0]=res[0].replace('La ristorazione Il materiale','Il materiale')
    fin=[]
    for r in res:
        r=r.strip(); r=r[0].upper()+r[1:]
        r=re.sub(r';$','.',r)
        if not re.search(r'[.:]$',r): r+='.'
        fin.append(r)
    return fin
if __name__=='__main__':
    C=cards();print(len(C))
    S=json.load(open('../w/trasc.json'))
    M=len(S)
    stoks=[toks(s['testo']) for s in S]
    N=len(C);ctoks=[sorted(set(toks(c))) for c in C]
    # match per item/seg
    m=np.zeros((N,M));tot=np.array([len(s) for s in stoks])
    for i,ct in enumerate(ctoks):
        for s,st in enumerate(stoks):
            m[i,s]=sum(1 for t in ct if any(match(t,u) for u in st))
    pm=np.concatenate([np.zeros((N,1)),np.cumsum(m,1)],1);pt=np.concatenate([[0],np.cumsum(tot)])
    L=16;G=12;NEG=-1e9
    f=np.full((N+1,M+1),NEG);bk={};f[0,0]=0
    for i in range(N):
        n=max(1,len(ctoks[i]))
        for j in range(M+1):
            if f[i,j]<=NEG/2:continue
            # null
            v=f[i,j]-0.25*n
            if v>f[i+1,j]: f[i+1,j]=v;bk[(i+1,j)]=(j,None)
            for a in range(j,min(M,j+G)):
                for b in range(a,min(M,a+L)):
                    ms=min(pm[i,b+1]-pm[i,a],n);un=(pt[b+1]-pt[a])-ms
                    sc=ms-0.12*max(0,un)-0.05*(a-j)
                    if ms<0.35*n: continue
                    v=f[i,j]+sc
                    if v>f[i+1,b+1]: f[i+1,b+1]=v;bk[(i+1,b+1)]=(j,(a,b))
    j=int(np.argmax(f[N]));res=[None]*N;i=N
    while i>0:
        pj,ab=bk[(i,j)];res[i-1]=ab;i-=1;j=pj
    out=[]
    for i,c in enumerate(C):
        ab=res[i]
        out.append({'i':i,'testo':c,'seg':ab,'t0':S[ab[0]]['inizio'] if ab else None,'t1':S[ab[1]]['fine'] if ab else None})
    json.dump(out,open('cards_al.json','w'),ensure_ascii=False,indent=1)
    nn=sum(1 for o in out if o['seg'] is None);print('senza tempo',nn)
    for o in out: print(o['i'], None if o['seg'] is None else (round(o['t0']/60,2),o['seg']), o['testo'][:60])
