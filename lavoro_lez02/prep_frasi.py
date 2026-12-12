import subprocess,re,json
t=subprocess.run(['pdftotext','-raw','dispensa.pdf','-'],capture_output=True,text=True).stdout
# rimuovi intestazione
t=t.replace('​','')
lines=[l.strip() for l in t.split('\n')]
# unisci righe in paragrafi: nuova riga inizia dopo riga che finisce con . : ; o prima di '-' bullet
par=[];cur=''
for l in lines:
    if not l: 
        continue
    if re.match(r'^[-•]\s',l):
        if cur: par.append(cur)
        cur=l[2:].strip(); continue
    if cur and re.search(r'[.:;]$',cur) and re.match(r'^[A-ZÈÀ]',l):
        par.append(cur); cur=l; continue
    cur=(cur+' '+l).strip() if cur else l
if cur: par.append(cur)
# spezza paragrafi in frasi
fr=[]
for p in par:
    p=re.sub(r'\s+',' ',p)
    parts=re.split(r'(?<=[a-zà-ù\)%0-9])\.\s+(?=[A-ZÈÀ])',p)
    for i,s in enumerate(parts):
        s=s.strip()
        if i<len(parts)-1 and not s.endswith('.'): s+='.'
        fr.append(s)
json.dump(fr,open('frasi_pdf.json','w'),ensure_ascii=False,indent=0)
for i,s in enumerate(fr): print(i,len(s),s[:90])
