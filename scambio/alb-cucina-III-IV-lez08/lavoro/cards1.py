import json,re,math
runs=json.load(open('runs.json'))
txt='';bold=[]
for t,b in runs:
    if t=='\n': t=' '
    txt+=t; bold+=[b]*len(t)
txt=re.sub(r'\s+',' ',txt)  # collapse (bold mask lost) -> rebuild
# rebuild with mask collapse
T='';B=[];prev=' '
for (t,b) in runs:
    if t=='\n': t=' '
    for ch in t:
        if ch==' ' and prev==' ': continue
        T+=ch;B.append(b);prev=ch
T=T.strip();B=B[:len(T)] if len(B)>=len(T) else B
# sentences
cut=[0]
for m in re.finditer(r'(?<=[.!?])\s+(?=[A-ZÀ-Ý])',T): cut.append(m.end())
cut.append(len(T)+1)
sent=[(cut[i],cut[i+1]-1 if i+2<len(cut) else len(T)) for i in range(len(cut)-1)]
def mark(a,b):
    s=T[a:b]; out='';inb=False
    for k,ch in enumerate(s):
        bb=B[a+k]
        if bb and not inb: out+='<b>';inb=True
        if not bb and inb: out+='</b>';inb=False
        out+=ch.replace('&','&amp;').replace('<','&lt;')
    if inb: out+='</b>'
    return out.replace('</b> <b>',' ')
cards=[]
def cap(h):
    m=re.match(r'((?:<b>)*)(.)(.*)',h,re.S); return m.group(1)+m.group(2).upper()+m.group(3)
def lines(n): return math.ceil(n/56)
for (a,b) in sent:
    s=T[a:b].strip()
    if len(s)<=250:
        cards.append(dict(lead=None,html=mark(a,b).strip())); continue
    # frase lunga: lead + elenco
    ci=s.find(':'); 
    if ci>0 and ci<len(s)*0.6 and ';' in s:
        lead=s[:ci+1]; rest_a=a+ci+1
        parts=[];st=rest_a
        for m in re.finditer(r';',T[rest_a:b]):
            parts.append((st,rest_a+m.start()+1));st=rest_a+m.end()
        parts.append((st,b))
        for (pa,pb) in parts:
            h=mark(pa,pb).strip()
            if h.endswith(';'): h=h[:-1]+'.'
            h=cap(h)
            cards.append(dict(lead=lead,html=h))
    elif ';' in s and len(s)>250:
        parts=[];st=a
        for m in re.finditer(r';',T[a:b]): parts.append((st,a+m.start()+1));st=a+m.end()
        parts.append((st,b))
        for (pa,pb) in parts:
            h=mark(pa,pb).strip()
            if h.endswith(';'): h=h[:-1]+'.'
            cards.append(dict(lead=None,html=cap(h)))
    else:
        cards.append(dict(lead=None,html=mark(a,b).strip()))
for c in cards: c['text']=re.sub('<[^>]+>','',c['html']).replace('&amp;','&')
print(len(cards), sum(1 for c in cards if len(c['text'])>250))
json.dump(cards,open('cards_raw.json','w'),ensure_ascii=False,indent=0)
for c in cards[:12]: print(len(c['text']),c['lead'] and c['lead'][:40],'|',c['text'][:70])
