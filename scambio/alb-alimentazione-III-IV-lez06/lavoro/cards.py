import json, re, subprocess, unicodedata, numpy as np
S='/tmp/claude-0/s/579334707190/scratchpad/'
txt=subprocess.run(['pdftotext',S+'mat/Lezione 6/Lezione 6 - I derivati.pptx.pdf','-'],capture_output=True,text=True).stdout
# rimuovi intestazione
txt=txt.split('I derivati',1)[1]
lines=[l.rstrip() for l in txt.split('\n')]
units=[];buf=''
def flush():
    global buf
    b=re.sub(r'\s+',' ',buf).strip()
    if b: units.append(b)
    buf=''
for l in lines:
    s=l.strip()
    if not s: continue
    if re.match(r'^[-•–]\s',s):
        flush(); buf=s[1:].strip()
        units_b=True
    else:
        buf+=' '+s if buf else s
    # fine bullet / frase: si chiude quando la riga finisce con ; o . e la riga dopo è un bullet o paragrafo nuovo: gestito al prossimo ciclo
flush()
# unità: i paragrafi contengono più frasi -> separa
def split_sent(u):
    parts=re.split(r'(?<=[.!?])\s+(?=[A-ZÀÈÉÌÒÙ«"\d])',u)
    out=[]
    for p in parts:
        out.append(p)
    return out
# ricostruzione: i bullet sono già separati ma i paragrafi no (la riga di paragrafo che segue un bullet si incolla). Rifacciamo riga per riga con regola: nuovo bullet o riga che segue una riga terminata da '.' con iniziale maiuscola e bullet precedente chiuso.
cards=[];cur='';kind=None
def push():
    global cur
    c=re.sub(r'\s+',' ',cur).strip()
    c=re.sub(r'(\d)\s*-\s*(\d)',r'\1 - \2',c)
    if c: cards.append(c)
    cur=''
prev_bullet=False
for l in lines:
    s=l.strip()
    if not s: continue
    b=bool(re.match(r'^[-•–]\s',s))
    if b:
        push(); cur=s[1:].strip(); prev_bullet=True
    else:
        if prev_bullet and cur.rstrip().endswith(('.',';',':')) and s[0].isupper():
            push(); prev_bullet=False
        cur+=(' ' if cur else '')+s
push()
final=[]
for c in cards:
    for p in split_sent(c): final.append(p.strip())
# dedupe consecutive duplicates (il PDF ripete 'potere coagulante/colorante')
out=[];seen=set()
for c in final:
    k=re.sub(r'\W','',c.lower())
    if k in seen and len(c)>30: continue
    seen.add(k); out.append(c)
json.dump(out,open('cards_raw.json','w'),ensure_ascii=False,indent=0)
print(len(final),len(out))
