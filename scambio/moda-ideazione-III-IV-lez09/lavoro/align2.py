import json,re,difflib,numpy as np
groups=json.load(open('groups.json'))
trasc=json.load(open('/work/asr/trasc.json'))
def norm(w): return re.sub(r"[^a-zàèéìòù0-9]","",w.lower())
W=[]
for s in trasc:
    cur=None
    for t,w in s['parole']:
        if w.startswith(' ') or cur is None:
            if cur: W.append((cur[0],norm(cur[1])))
            cur=[t,w]
        else: cur[1]+=w
    if cur: W.append((cur[0],norm(cur[1])))
W=[(t,n) for t,n in W if n]
N=len(W); words=[w for _,w in W]
vocab=sorted(set(words))
cache={}
def m(a,b):
    k=(a,b)
    if k not in cache: cache[k]= a==b or (min(len(a),len(b))>=4 and difflib.SequenceMatcher(None,a,b).ratio()>0.8) or (a.isdigit() and b.isdigit() and a==b)
    return cache[k]
def toks(s): return [n for n in (norm(w) for w in s.split()) if n and len(n)>1 or n.isdigit()]
G=len(groups); S=np.zeros((G,N))
for g,gr in enumerate(groups):
    tk=toks(gr['intro'])[:10]
    for p in range(N):
        win=words[p:p+18]; sc=0;u=0
        for t in tk:
            for q in range(u,len(win)):
                if m(t,win[q]): sc+=1;u=q+1;break
        S[g,p]=sc/len(tk)
# DP monotone; skipping allowed with score 0 but tracked
NEG=-1e9
dp=np.full((G,N),NEG);bk=np.zeros((G,N),int)
dp[0]=S[0]
for g in range(1,G):
    best=np.maximum.accumulate(dp[g-1]); arg=np.zeros(N,int)
    # argmax prefix
    cur=-1;cv=NEG
    for p in range(N):
        if dp[g-1][p]>cv: cv=dp[g-1][p];cur=p
        arg[p]=cur
    for p in range(1,N):
        dp[g][p]=best[p-1]+S[g,p]-0.0; bk[g][p]=arg[p-1]
p=int(np.argmax(dp[G-1]));pos=[p]
for g in range(G-1,0,-1):
    p=int(bk[g][p]);pos.append(p)
pos=pos[::-1]
for g,gr in enumerate(groups):
    gr['t']=W[pos[g]][0];gr['score']=round(float(S[g,pos[g]]),2)
    print(g,gr['score'],round(gr['t'],1),gr['intro'][:60])
json.dump(groups,open('groups2.json','w'),ensure_ascii=False,indent=1)
