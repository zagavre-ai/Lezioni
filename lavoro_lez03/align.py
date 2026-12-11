import re, json, subprocess, unicodedata, numpy as np
raw = subprocess.run(['pdftotext','-raw','/home/user/w/lez03/Lezione 3 - Seta.pdf','-'],capture_output=True,text=True).stdout
raw = raw.replace('​','')
lines=[l.strip() for l in raw.split('\n') if l.strip()]
# drop header
i0=[i for i,l in enumerate(lines) if l.startswith('Ogni tessuto')][0]
body=[]
for l in lines[i0:]:
    body.append(l)
bul=re.compile(r'^([-–•○▪]||)\s*')
units=[]; cur=''
def push():
    global cur
    c=re.sub(r'\s+',' ',cur).strip()
    if c: units.append(c)
    cur=''
for l in body:
    b=bul.match(l)
    if b:
        l=bul.sub('',l)
        # continuation bullets (previous unit incomplete)
        if cur and not re.search(r'[.;:?]\s*$',cur) and l[:1].islower() and not re.match(r'^[a-zA-Zà-ù ]{3,40}:',l):
            cur+=' '+l; continue
        push(); cur=l; continue
    cur+=' '+l
    # sentence splits inside paragraph: split at '. ' + capital
    parts=re.split(r'(?<=[.?;])\s+(?=[A-ZÈÉL«“"(])',cur)
    if len(parts)>1:
        for p in parts[:-1]:
            units.append(re.sub(r'\s+',' ',p).strip())
        cur=parts[-1]
push()
# post fixes
fix=[]
for u in units:
    u=u.replace('beta- cheratina','beta-cheratina').replace('chimico- fisico','chimico-fisico').replace(' ,',',').replace('gelso bianco ,','gelso bianco,')
    fix.append(u)
units=fix
json.dump(units,open('units.json','w'),ensure_ascii=False,indent=0)
print(len(units),sum(len(u.split()) for u in units))
