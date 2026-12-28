import re,json,subprocess
P='/tmp/claude-0/s/191182606196/scratchpad/mat/Lezione 5/Lezione 5 - Origine animale.pptx.pdf'
t=subprocess.run(['pdftotext','-raw',P,'-'],capture_output=True,text=True).stdout
t=t.replace('\f','\n')
L=[l.strip() for l in t.split('\n')]
# righe: titolo
start=[i for i,l in enumerate(L) if l.startswith('Origine animale')][0]
L=L[start+1:]
txt=[]
for l in L:
    if not l: continue
    txt.append(l)
# unisco righe in paragrafi: i bullet (-, ●) iniziano nuovo item
items=[];cur=''
for l in txt:
    if re.match(r'^(-|●|-\s)\s*',l) and (l.startswith('-') or l.startswith('●')):
        if cur: items.append(cur)
        cur=re.sub(r'^[-●]\s*','',l)
    else:
        cur=(cur+' '+l).strip() if cur else l
if cur: items.append(cur)
txt=' '.join(items) if False else None
# per ogni item (paragrafo o bullet) separo in frasi
cards=[]
for it in items:
    it=re.sub(r'\s+',' ',it)
    parts=re.split(r'(?<=[\.\?\!:;])\s+(?=[A-ZÀ-Ü«“"(])',it) if False else re.split(r'(?<=[\.\?\!])\s+(?=[A-ZÀ-ÜI«“"(\d])',it)
    cards+= [p.strip() for p in parts if p.strip()]
json.dump(cards,open('cards_raw.json','w'),ensure_ascii=False,indent=0)
for i,c in enumerate(cards): print(i,len(c.split()),c[:110])
