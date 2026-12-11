import json,re,difflib,sys
sys.path.insert(0,'.')
from fix_testo import fix
D=json.load(open('/work/trascr.json'))
PN={'Teflon','Movil','Leavin','Vinyon','Saran','Kuralon','Meraklon','Courlene','Vistanex','Orlon','Leacril','Verel','Dynel','Plexiglas','Perlon','Rilsan','Terital','Dacron','Terylene','Euracril','Vinavil','Edivil','Ziegler','Natta','Giappone','Italia','Lewis','Kevlar','Nomex','Buna','PVC','UV','Formica','Moplen','Algoflon','Fluon','Novecento','Du','Montefibre','Carothers'}
def norm(w): return re.sub(r"[^a-zà-ÿ0-9]","",w.lower())
def parole(s):
    out=[];cur=None
    for t,tok in s['parole']:
        if tok.startswith(' ') or cur is None:
            if cur: out.append(cur)
            cur=[t,tok.strip()]
        else: cur[1]+=tok
    if cur: out.append(cur)
    return out
pieces=[]  # (seg, t_start, text)
for i,s in enumerate(D):
    ft=fix(i,s['testo'])
    if not ft: continue
    ow=parole(s); nw=ft.split(' ')
    a=[norm(w[1]) for w in ow]; b=[norm(w) for w in nw]
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
    tm=[None]*len(nw)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size): tm[blk.b+k]=ow[blk.a+k][0]
    # interpola
    last=s['inizio']
    for j in range(len(nw)):
        if tm[j] is None:
            nxt=next((tm[k] for k in range(j+1,len(nw)) if tm[k] is not None),s['fine'])
            tm[j]=last if last<=nxt else nxt
        last=tm[j]
    # forza monotono
    for j in range(1,len(tm)): tm[j]=max(tm[j],tm[j-1])
    # dividi in frasi dentro il segmento
    cur=[];
    for j,w in enumerate(nw):
        cur.append(j)
        if re.search(r'[.?!]$',w) and j+1<len(nw) and re.match(r'[A-ZÀ-Ý«"]',nw[j+1]):
            pieces.append((i,[nw[k] for k in cur],[tm[k] for k in cur])); cur=[]
    if cur: pieces.append((i,[nw[k] for k in cur],[tm[k] for k in cur]))
# unisci
frasi=[];buf=None
def chiudi():
    global buf
    if buf:
        t=' '.join(buf['w']);t=re.sub(r'\s+([,.;:?!])',r'\1',t)
        if not re.search(r'[.?!]$',t): t=re.sub(r'[,;:]$','',t)+'.'
        buf['testo']=t; frasi.append(buf); buf=None
for (i,w,tt) in pieces:
    txt=' '.join(w)
    if buf is None:
        buf=dict(w=list(w),t=list(tt),seg0=i,seg1=i); continue
    term=bool(re.search(r'[.?!]$',buf['w'][-1]))
    low=bool(re.match(r'[a-zà-ÿ]',w[0]))
    if term and not low:
        chiudi(); buf=dict(w=list(w),t=list(tt),seg0=i,seg1=i); continue
    # unisci
    if term: buf['w'][-1]=re.sub(r'[.?!]$','',buf['w'][-1])
    if not low and re.sub(r'[^\wÀ-ÿ]','',w[0]) not in PN and not re.match(r'^[A-Z]{2,}',w[0]): w=[w[0][0].lower()+w[0][1:]]+w[1:]
    buf['w']+=w;buf['t']+=tt;buf['seg1']=i
chiudi()
for k,f in enumerate(frasi):
    f['id']=k; f['t0']=round(f['t'][0],2); f['t1']=round(f['t'][-1],2); f['nparole']=len(f['w'])
    del f['w'],f['t']
    f['testo']=f['testo'][0].upper()+f['testo'][1:]
json.dump(frasi,open('/work/dati/frasi.json','w'),ensure_ascii=False,indent=0)
L=[len(f['testo']) for f in frasi]
print(len(frasi),'frasi; lunghezza media',sum(L)//len(L),'max',max(L),'>420:',sum(1 for x in L if x>420))
for f in frasi[:25]: print(f['id'],f['t0'],f['seg0'],f['seg1'],f['testo'][:150])
