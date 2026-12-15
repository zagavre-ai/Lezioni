import re, json
txt=open('/tmp/w/dispensa.txt').read()
lines=txt.split('\n')
# salta intestazione
start=[i for i,l in enumerate(lines) if l.strip().startswith('Il sistema moda è stato')][0]
lines=lines[start:]
out=[];cur=''
for l in lines:
    s=l.strip()
    if not s: continue
    if re.match(r'^[-–•]\s+',s):
        if cur: out.append(cur); cur=''
        cur=re.sub(r'^[-–•]\s+','',s)
    else:
        cur=(cur+' '+s) if cur else s
    # chiudi paragrafo ? gestito dopo
if cur: out.append(cur)
# spezza in frasi: '. ' seguito da maiuscola, escluse sigle
ABB=('J','I','W','S','Dr','Prof','N')
units=[]
for p in out:
    p=re.sub(r'\s+',' ',p)
    # proteggi
    p=p.replace('J. Crew','J. Crew').replace('I.W.S.','I.W.S ').replace('(International','(International')
    parts=re.split(r'(?<=[\.\?!:])\s+(?=[A-ZÀ-Ý“«"])',p)
    for q in parts:
        q=q.replace(' ',' ').strip()
        if q: units.append(q)
json.dump(units,open('units.json','w'),ensure_ascii=False,indent=0)
print(len(units))
for i,u in enumerate(units): print(i,len(u),u[:80])
