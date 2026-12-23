import re,json
L=open('/home/user/w/mat/slide.txt').read().split('\n')
# start after title lines
i0=next(i for i,l in enumerate(L) if 'analisi dell' in l)
items=[]  # (kind,text)
cur=None
def flush():
    global cur
    if cur: items.append(cur); cur=None
for l in L[i0:]:
    if not l.strip(): flush(); continue
    m=re.match(r'^\s*-\s+(.*)',l)
    if m:
        flush(); cur=['b',m.group(1).strip()]; continue
    if re.match(r'^\s{3,}\S',l) and cur and cur[0]=='b':
        cur[1]+=' '+l.strip(); continue
    if cur and cur[0]=='p': cur[1]+=' '+l.strip()
    elif cur and cur[0]=='b': flush(); cur=['p',l.strip()]
    else: cur=['p',l.strip()]
flush()
out=[]
for k,t in items:
    t=re.sub(r'\s+',' ',t)
    if k=='b': out.append(t); continue
    t=t.replace('a.C.','a_C_')
    for s in re.split(r'(?<=[.!?])\s+(?=[A-ZÈÀ"«])',t):
        s=s.replace('a_C_','a.C.').strip()
        if s: out.append(s)
# refusi
fix={"Il peplo si classifica può essere classificato in:":"Il peplo può essere classificato in:","la transumanza della vita umana":"la transumanza della vita umana"}
out=[fix.get(s,s) for s in out]
json.dump(out,open('/home/user/w/pr/frasi.json','w'),ensure_ascii=False,indent=0)
print(len(out)); 
import statistics;print(statistics.mean(len(s) for s in out),max(len(s) for s in out))
for s in out[:8]+out[100:104]:print('-',s[:100])
