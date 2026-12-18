import re, json, subprocess
t=subprocess.run(['pdftotext','-raw','/home/work/mat/Lezione.3.-.I.creali.pptx.pdf','-'],capture_output=True,text=True).stdout
lines=[l.strip() for l in t.split('\n')]
lines=[l for l in lines if l and not re.fullmatch(r'\d+',l)]
# salta intestazione
units=[]; cur=''
def flush():
    global cur
    if cur.strip(): units.append(cur.strip())
    cur=''
for l in lines:
    bullet=re.match(r'^[-–•]\s*(.*)',l)
    if bullet:
        flush(); cur=bullet.group(1); continue
    if cur and re.search(r'[.:;]$',cur) and l[:1].isupper(): flush()
    cur=(cur+' '+l).strip()
flush()
# dividi in frasi
out=[]
for u in units:
    parts=re.split(r'(?<=[a-zà-ù\)%0-9]\.)\s+(?=[A-ZÀ-Ù«"])',u)
    out+= [p.strip() for p in parts if p.strip()]
json.dump(out,open('/home/work/trasc/unita.json','w'),ensure_ascii=False,indent=0)
for k,u in enumerate(out): print(k,len(u),u[:95])
