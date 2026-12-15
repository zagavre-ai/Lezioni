import json,re,unicodedata,difflib,subprocess
W='/tmp/claude-0/s/951941295389/scratchpad/w/'
t=json.load(open(W+'tr/lez3.json'))
# parole intere con tempo
words=[]
for s in t:
    for tm,p in s['parole']:
        if p.startswith(' ') or not words: words.append([tm,p.strip(),s['inizio']])
        else: words[-1][1]+=p
def norm(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if unicodedata.category(c)!='Mn')
    return re.sub(r'[^a-z0-9]','',w)
for w in words: w.append(norm(w[1]))
words=[w for w in words if w[3]]
# PDF -> testo
raw=subprocess.run(['pdftotext','-raw',W+'mat/Lezione 3 - Marketing.pdf','-'],capture_output=True,text=True).stdout
raw=raw.replace('​','').replace('\x0c','\n')
lines=[l.strip() for l in raw.split('\n') if l.strip()]
# salta frontespizio (prime righe fino a "marketing e l'analisi dell'ambiente...")
i0=next(i for i,l in enumerate(lines) if l.startswith('Il termine marketing'))
lines=lines[i0:]
blocks=[]; cur=''
for l in lines:
    if re.match(r'^[-–•]\s*',l) :
        if cur: blocks.append(cur); 
        cur='B'+re.sub(r'^[-–•]\s*','',l)
    else:
        if cur.startswith('B') and re.search(r'[.;:]$',cur) and l[:1].isupper():
            blocks.append(cur); cur=l
        else: cur=(cur+' '+l) if cur else l
blocks.append(cur)
# spezza i paragrafi in frasi
cards=[]
for b in blocks:
    if b.startswith('B'):
        cards.append({'t':b[1:].strip(),'b':True}); continue
    # il blocco puo contenere piu frasi, ma anche finire con ':' che introduce elenco
    parts=re.split(r'(?<=[.!?])\s+(?=[A-ZÈÉÀ€0-9L\'])',b)
    for p in parts:
        if p.strip(): cards.append({'t':p.strip(),'b':False})
# allineamento a finestra (stem a 5 lettere)
stem=lambda w:w[:5]
ws=[stem(w[3]) for w in words]
pos=0; res=[]
for c in cards:
    toks=[stem(norm(x)) for x in c['t'].split() if len(norm(x))>3]
    ts=set(toks); L=len(toks); Wn=int(L*1.5)+6
    best=(-1,pos)
    for p in range(pos,min(len(words)-5,pos+350)):
        win=ws[p:p+Wn]; sc=len(ts&set(win))/max(1,len(ts))
        head=sum(1 for x in toks[:3] if x in ws[p:p+10])/3
        sc=sc+0.6*head-(p-pos)*0.0004
        if sc>best[0]: best=(sc,p)
    p=best[1]
    q=next((j for j in range(p,min(len(words),p+25)) if ws[j] in toks[:3]),p)
    q=min(q,len(words)-1); c["t0"]=words[q][0]; c['sc']=round(best[0],2); pos=q+1
    res.append(c)
json.dump(res,open('cards.json','w'),ensure_ascii=False,indent=0)
print(len(res), 'basso:',[ (i,c['sc']) for i,c in enumerate(res) if c['sc']<0.9])
