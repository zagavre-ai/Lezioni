import json,re,unicodedata,subprocess,bisect
import numpy as np
W='/home/user/w/'
def stem(w):return w[:5]
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    return re.sub(r"[^a-z0-9]+"," ",s).split()
# trascrizione
tr=json.load(open(W+'trasc.json'))
words=[];times=[]
for sg in tr:
    for t,w in sg['parole']:
        for x in norm(w): words.append(x);times.append(t)
# join subwords: parole sono pezzi (' og','ni') -> ricostruisco parole intere
words=[];times=[]
for sg in tr:
    cur='';t0=None
    for t,w in sg['parole']:
        if w.startswith(' ') and cur:
            for x in norm(cur):words.append(x);times.append(t0)
            cur='';t0=None
        if t0 is None:t0=t
        cur+=w
    for x in norm(cur):words.append(x);times.append(t0)
print(len(words),'parole trascritte')
# PDF
import fitz
doc=fitz.open(W+'mat/Lezione.2.-.Sartoria.pdf')
sents=[]
items=[]  # (pagina, testo, bullet)
buf='';bpg=None;bbul=False
def flush():
    global buf,bpg,bbul
    if buf.strip():items.append((bpg,buf.strip(),bbul))
    buf='';bpg=None;bbul=False
for pi,pg in enumerate(doc):
    if pi==0:continue
    lines=[l.strip() for l in pg.get_text('text').split('\n') if l.strip()]
    for l in lines:
        if re.match(r'^[-•–▪●]\s+',l):
            flush();buf='\x02%d\x03'%(pi+1)+re.sub(r'^[-•–▪●]\s+','',l);bpg=pi+1;bbul=True
        else:
            if bpg is None:bpg=pi+1
            if l is lines[0]:l='\x02%d\x03'%(pi+1)+l
            buf=(buf+' '+l) if buf else l
            if bbul and buf.endswith(('.',';')) is False and False:pass
flush()
for pg,it,b in items:
    parts=[it] if b else re.split(r'(?<=[.!?])\s+(?=[A-ZÀ-Ù«"])',it)
    cur=pg
    for p in parts:
        m=re.findall('\x02(\\d+)\x03',p)
        pgs=int(m[0]) if m else cur
        if m:cur=int(m[-1])
        p=re.sub('\x02\\d+\x03','',p).strip()
        if len(p.split())>=3:
            p=p[0].upper()+p[1:]
            sents.append((pgs,p))
print(len(sents),'frasi PDF')
json.dump(sents,open(W+'prod/sents.json','w'),ensure_ascii=False)
words=[stem(w) for w in words]
N=len(words);idx={}
for i,w in enumerate(words):idx.setdefault(w,[]).append(i)
res=[]
for si,(pg,s) in enumerate(sents):
    sw=[stem(w) for w in norm(s)];cw=[w for w in sw if len(w)>=4] or sw
    L=int(len(sw)*1.5)+4
    cov=np.zeros(N+L+2)
    for w in set(cw):
        for p in idx.get(w,[]):
            lo=max(0,p-L+1);cov[lo:p+1]+=1
    sc=cov[:N]/len(set(cw))
    cands=[]
    order=np.argsort(-sc)[:400]
    used=[]
    for j in order:
        if sc[j]<0.5:break
        if all(abs(j-u)>L for u in used):used.append(j);cands.append((int(j),float(sc[j])))
        if len(cands)>=3:break
    res.append(cands)
# DP monotono
best=[];prev=[]
nodes=[(si,j,sc) for si,c in enumerate(res) for j,sc in c]
dp=[0]*len(nodes);pr=[-1]*len(nodes)
for a,(si,j,sc) in enumerate(nodes):
    dp[a]=sc
    for b in range(a):
        sj,jj,_=nodes[b]
        if sj<si and jj<j and dp[b]+sc>dp[a]:dp[a]=dp[b]+sc;pr[a]=b
end=max(range(len(nodes)),key=lambda a:dp[a]);ch=[]
a=end
while a!=-1:ch.append(nodes[a]);a=pr[a]
ch=ch[::-1]
out={}
for si,j,sc in ch:
    sw=[stem(w) for w in norm(sents[si][1])][:4]
    k=j
    for q in range(max(0,j-2),j+8):
        if words[q] in sw:k=q;break
    out[si]=(times[k],sc)
json.dump({str(k):v for k,v in out.items()},open(W+'prod/align.json','w'))
print(len(out),'frasi allineate su',len(sents))
for si in list(out)[:12]:print(round(out[si][0],1),round(out[si][1],2),sents[si][1][:70])

miss=[si for si in range(len(sents)) if si not in out]
print('NON allineate:',len(miss))
for si in miss:print(si,sents[si][0],sents[si][1][:90])
