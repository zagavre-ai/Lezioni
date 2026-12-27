import pymupdf, re, json
d=pymupdf.open('/home/user/work/mat/Lezione 16/Lezione 16 - Lavorazione.pdf')
items=[]  # (pagina, testo, bullet)
for pi,p in enumerate(d):
    if pi==0: continue
    lines=[l.rstrip() for l in p.get_text().split('\n') if l.strip()]
    cur=None
    for l in lines:
        s=l.strip()
        if re.fullmatch(r'[-–•●]',s): cur=['','b']; items.append([pi+1,cur]); continue   # bullet su riga a sé
        m=re.match(r'^[-–•●]\s*(.*)',s)
        if m: cur=[m.group(1),'b']; items.append([pi+1,cur]); continue
        if cur is None or (cur[1]=='b' and False): cur=['','p']; items.append([pi+1,cur])
        cur[0]=(cur[0]+' '+s).strip()
        if cur[1]=='p' and False: pass
# unisci paragrafi spezzati tra pagine e dentro lista; dividi in frasi
out=[]
for pg,(t,k) in items:
    t=re.sub(r'\s+',' ',t).strip()
    if not t: continue
    parts=re.split(r'(?<=[.!?])\s+(?=[A-ZÀ-Ü«"])',t)
    for x in parts: out.append([pg,x])
# unisci frammenti: elementi che non iniziano con maiuscola e frase precedente non finita
res=[]
for pg,t in out:
    if res and (not res[-1][1].rstrip().endswith(('.',':',';','?','!'))) and not t[0].isupper() :
        res[-1][1]+=' '+t
    else: res.append([pg,t])
for r in res:
    r[1]=re.sub(r'\s+([;:,.])',r'\1',r[1])
for r in res:
    t=r[1].strip(); t=t[0].upper()+t[1:]
    if t.endswith(';'): t=t[:-1]+'.'
    r[1]=t
m2=[]
for r in res:
    if m2 and len(r[1])<55 and m2[-1][2] and len(m2[-1][1])<400:
        m2[-1][1]+='\n'+r[1]; continue
    m2.append([r[0],r[1],len(r[1])<55])
res=[[a,b] for a,b,c in m2]
json.dump(res,open('frasi_slide.json','w'),ensure_ascii=False,indent=0)
L=[len(t) for _,t in res]; print(len(res),max(L),sum(L)/len(L))
for pg,t in res[:12]: print(pg,len(t),t[:110])
