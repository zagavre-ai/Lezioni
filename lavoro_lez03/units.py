import re, json, subprocess, sys
raw = subprocess.run(['pdftotext','-raw','/home/user/w/lez03/Lezione 3 - Seta.pdf','-'],capture_output=True,text=True).stdout
lines=[l.rstrip() for l in raw.split('\n')]
# join: bullets start with '-', '○', '•' or '-' ; paragraphs lines wrap
out=[]; cur=''
def flush():
    global cur
    if cur.strip(): out.append(cur.strip())
    cur=''
bul=re.compile(r'^\s*([-–•○▪]||)\s*')
for l in lines:
    if not l.strip(): continue
    if bul.match(l):
        flush(); cur=bul.sub('',l)+' '
        out.append('§B') if False else None
        cur='\x01'+cur  # mark bullet
    else:
        # new paragraph if previous ends with sentence end and this starts uppercase and previous line short
        if cur and re.search(r'[.:;]\s*$',cur) and re.match(r'^[A-ZÈÉ«L’\']',l.strip()) and not cur.startswith('\x01'):
            flush()
        cur+=l.strip()+' '
flush()
# fix hyphen splits "beta- keratina"
txt=[]
for p in out:
    p=re.sub(r'(\w)- (\w)',r'\1\2',p) if False else p
    txt.append(p)
json.dump(txt,open('paras.json','w'),ensure_ascii=False,indent=0)
print(len(txt))
for p in txt[:12]: print(repr(p[:120]))
