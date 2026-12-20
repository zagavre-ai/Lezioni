import json,re,unicodedata
W=json.load(open('/home/user/work/W.json'))
def norm(s): 
    s=unicodedata.normalize('NFD',s.lower());s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    return re.sub(r'[^a-z0-9]','',s)
CH=[];TM=[]
for t,w in W:
    n=norm(w)
    for c in n: CH.append(c);TM.append(t)
STR=''.join(CH)
def find(phrase,near,win=30):
    p=norm(phrase);best=None
    for m in re.finditer(re.escape(p),STR):
        t=TM[m.start()]
        if abs(t-near)<=win and (best is None or abs(t-near)<abs(best-near)): best=t
    if best is None: raise KeyError((phrase,near))
    return best
