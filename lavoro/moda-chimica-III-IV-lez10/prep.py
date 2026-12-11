import re,json
L=[l.strip() for l in open('/work/lez10/pdf.txt',encoding='utf8')]
L=[l for l in L if l]
# salta intestazione (fino a 'Ausiliari')
i=L.index('Ausiliari'); L=L[i+1:]
t=''
for l in L:
    if t.endswith('-') and not t.endswith(' -'): t+=l
    else: t+=(' ' if t else '')+l
t=re.sub(r'\s+',' ',t)
S=re.split(r'(?<=[.;:?!])\s+(?=[A-ZÈÉÀ«"“L’\'])',t)
S=[s.strip() for s in S if len(s.strip())>3]
json.dump(S,open('/work/lez10/b/pdf_frasi.json','w'),ensure_ascii=False,indent=0)
print(len(S));
for k,s in enumerate(S[:12]): print(k,s[:100])
