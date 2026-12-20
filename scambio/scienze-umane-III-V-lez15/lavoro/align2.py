import json,re,sys,difflib
sys.path.insert(0,'.')
from slides_data import P
exec(open('align.py').read().split("SL=[")[0].split("pid=")[0])  # segs, cuts, cl
pid={p['id']:p for p in P}
src=open('align.py').read()
KEYS=eval(src[src.index('KEYS=')+5:src.index("ev=[];rep=[]")])
ARGR={1:(36.64,347.07),2:(347.07,960.54),3:(960.54,1477.89),4:(1477.89,1869.03)}
def toks(s):
    s=re.sub(r'<[^>]+>','',s.lower()); return [w for w in re.findall(r"[a-zàèéìòù]+",s) if len(w)>=5]
def tsim(card,seg):
    ct=toks(card);st=toks(seg)
    if not ct: return 0
    n=sum(1 for w in ct if any(difflib.SequenceMatcher(None,w,v).ratio()>=0.82 for v in st))
    return n/(len(ct)**0.5)
ev=[];rep=[]
for a,(A,B) in ARGR.items():
    ss=[s for s in segs if s['a']>=A-0.3 and s['b']<=B+0.3]
    cards=[(p['id'],k) for p in P if p['arg']==a for k in range(len(p['c']))]
    pats={c:re.compile(KEYS[c]) for c in cards}
    txt={c:pid[c[0]]['c'][c[1]][0]+pid[c[0]]['c'][c[1]][1] for c in cards}
    n=len(ss); H={c:[len(pats[c].findall(s['t'].lower()))+1.2*tsim(txt[c],s['t']) for s in ss] for c in cards}
    cur=cards[0]; seq=[(ss[0]['a'] if ss else A,cur)]; last=A
    for j in range(n):
        w={c:H[c][j]+0.5*(H[c][j+1] if j+1<n else 0)+0.3*(H[c][j-1] if j>0 else 0) for c in cards}
        for c in cards:
            if a==3 and ((c[0].startswith('D') and ss[j]['a']>=1104) or (not c[0].startswith('D') and 966<ss[j]['a']<1100)): w[c]=-9
        best=max(cards,key=lambda c:w[c])
        if best!=cur and w[best]>=1.6 and w[best]>w[cur]+0.4 and ss[j]['a']-seq[-1][0]>=5:
            cur=best; seq.append((ss[j]['a'],cur))
    seq[0]=(A,seq[0][1])
    for i,(t,c) in enumerate(seq):
        e=seq[i+1][0] if i+1<len(seq) else B
        ev.append((t,e,c[0],c[1])); rep.append((a,round(t),round(e-t),c))
json.dump([(cl(t),cl(e),p,k) for t,e,p,k in ev],open('eventi.json','w'))
for r in rep: print(r)
