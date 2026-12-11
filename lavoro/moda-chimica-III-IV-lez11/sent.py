import re,json,unicodedata
t=open('pdf_marked.txt').read()
t=t.replace('⟦- ','\n⟦').replace('⟦ - ','\n⟦')
t=re.sub(r'(?<=[;:.])\s+-\s+(?=\S)','\n',t)
t=re.sub(r'\s-\s+(?=(coloranti|lana|seta|cotone|acetato|poliesteri|Alcoli|Fenoli|Aldeidi|Ammine|Acidi|Doppi|\d))','\n',t)
sents=[]
for line in t.split('\n'):
    line=line.strip()
    if not line: continue
    # split sentences at '. ' + capital (avoid 'es.' and single caps like C.I.E.)
    parts=re.split(r'(?<=[a-zàèéìòù0-9\)\]⟧][.?!])\s+(?=[⟦]?[A-ZÀÈÉ])',line)
    buf=''
    for p in parts:
        if buf and (re.search(r'\b(es|ad|cfr|C\.I\.E|Prof)\.$',buf)): buf+=' '+p
        else:
            if buf: sents.append(buf)
            buf=p
    if buf: sents.append(buf)
res=[]
for s in sents:
    s=s.strip()
    if s.endswith(';'): s=s[:-1]+'.'
    res.append(s)
json.dump(res,open('sents_raw.json','w'),ensure_ascii=False,indent=0)
print(len(res))
for i,s in enumerate(res): print(i,len(s),s[:110].replace('⟦','').replace('⟧',''))
