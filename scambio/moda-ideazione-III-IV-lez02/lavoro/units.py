import re,subprocess,json
pdf='../lez/Lezione 2/Lezione 2 - Il costume egiziano.pdf'
t=subprocess.run(['pdftotext','-layout',pdf,'-'],capture_output=True,text=True).stdout
pages=t.split('\f')
L=[]
for pi,pg in enumerate(pages,1):
    for l in pg.split('\n'):
        if l.strip(): L.append((pi,l))
paras=[]  # [kind,page,text]
for pi,l in L:
    s=l.strip()
    m=re.match(r'^[-•–]\s+(.*)',s)
    if m: paras.append(['b',pi,m.group(1)]); continue
    if paras and paras[-1][0]=='b' and not re.match(r'^[A-ZÀ-Ý]',s): paras[-1][2]+=' '+s; continue
    if paras and paras[-1][0]=='b' and not paras[-1][2].rstrip().endswith((';','.',':')): paras[-1][2]+=' '+s; continue
    if paras and paras[-1][0]=='p' and not (paras[-1][2].rstrip().endswith(('.',':','!','?')) and l[:1]!=' ' and False) :
        # continue paragraph unless previous ended with period and this starts uppercase at same layout
        prev=paras[-1][2].rstrip()
        if prev.endswith(('.',':','!','?')) and re.match(r'^[A-ZÀ-Ý«"]',s) and (len(prev)<0 or True):
            paras.append(['p',pi,s]); continue
        paras[-1][2]+=' '+s; continue
    paras.append(['p',pi,s])
units=[]
for k,p,tx in paras:
    tx=re.sub(r'\s+',' ',tx).strip()
    if k=='b': units.append({'p':p,'k':'b','t':tx}); continue
    for s in re.split(r'(?<=[.!?:])\s+(?=[A-ZÀ-Ý«"])',tx):
        if s.strip(): units.append({'p':p,'k':'s','t':s.strip()})
# merge fragments created by splitting at 'a.C.' etc: a fragment ending in 'a.C.' followed by capital is rare -> skip
json.dump(units,open('units.json','w'),ensure_ascii=False,indent=0)
print(len(units))
import collections
print(max(len(u['t']) for u in units))
for u in units: 
    if len(u['t'])>330: print(u['p'],len(u['t']),u['t'][:80])
