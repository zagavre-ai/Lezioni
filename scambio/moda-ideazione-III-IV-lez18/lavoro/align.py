import json,re,difflib,unicodedata
L='/tmp/claude-0/s/859877325679/scratchpad/lez/'
raw=open('pdf_raw.txt').read().split('\n')
raw=raw[4:]  # salta intestazione
# paragrafi: unisci righe; il "- " apre una nuova voce; riga che finisce con . : ; dopo cui segue Maiuscola = nuovo blocco
items=[];cur=''
def flush():
    global cur
    if cur.strip(): items.append(cur.strip())
    cur=''
for ln in raw:
    ln=ln.strip()
    if not ln: continue
    if ln.startswith('- '):
        flush(); cur=ln[2:]; continue
    cur+=(' ' if cur else '')+ln
flush()
# spezza in frasi
sents=[]
for it in items:
    parts=re.split(r'(?<=[.:;])\s+(?=[A-ZÀ-Ý«“])',it)
    # evita spezzare dopo abbreviazioni/numeri
    for p in parts:
        p=p.strip()
        if sents and len(p)<25 and not p.endswith('.'): sents[-1]+=' '+p; continue
        sents.append(p)
def norm(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if unicodedata.category(c)!='Mn')
    return re.sub(r"[^a-z0-9]",'',w)
asr=json.load(open(L+'trasc.json'))
aw=[];at=[]
for s in asr:
    for t,p in s['parole']:
        n=norm(p)
        if n: aw.append(n); at.append(t)
pw=[];ps=[]
for i,s in enumerate(sents):
    for w in s.split():
        n=norm(w)
        if n: pw.append(n); ps.append(i)
sm=difflib.SequenceMatcher(None,pw,aw,autojunk=False)
tm=[None]*len(pw)
for a,b,n in sm.get_matching_blocks():
    for k in range(n): tm[a+k]=at[b+k]
# per frase: tempo della prima parola abbinata e dell'ultima, copertura
out=[]
for i,s in enumerate(sents):
    idx=[k for k in range(len(pw)) if ps[k]==i]
    mt=[(k,tm[k]) for k in idx if tm[k] is not None]
    cov=len(mt)/max(1,len(idx))
    out.append({'i':i,'testo':s,'t0':mt[0][1] if mt else None,'t1':mt[-1][1] if mt else None,'cov':round(cov,2),'n':len(idx)})
json.dump(out,open('sents.json','w'),ensure_ascii=False,indent=0)
bad=[o for o in out if o['cov']<0.5]
print(len(out),'frasi; copertura<0.5:',len(bad))
prev=0
for o in out:
    flag='' if o['cov']>=.5 else ' ??'
    print(o['i'],o['t0'],o['cov'],o['testo'][:60],flag)
