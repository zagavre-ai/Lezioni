import json,re,math,collections
import numpy as np
STOP=set("""il lo la i gli le un uno una di a da in con su per tra fra e ed o ma che chi cui non si è sono come anche più quindi dei delle del della dello degli dalla dal dai dalle nel nella nei nelle sul sulla sui alle al agli ai allo alla ad essere viene vengono può possono molto poi invece però cioè quello quella questo questa questi queste appunto allora ecco quindi ovvero ha hanno hanno avere ho fa fanno fatto dove quando perché perchè se ne ci vi mi ti lo l d un' dell dall nell sull all coi""".split())
def norm(s):
    s=s.lower().replace("’","'")
    return re.findall(r"[a-zàèéìòóù]+",s)
def stem(w): return w[:6]
def toks(s): return [stem(w) for w in norm(s) if w not in STOP and len(w)>=4]
def words(tr):
    W=[]
    for s in tr:
        cur=None
        for t,p in s['parole']:
            if p.startswith(' ') or cur is None:
                if cur: W.append(cur)
                cur=[t,p.strip()]
            else: cur[1]+=p
        if cur: W.append(cur)
    return W
def align(units,tr):
    N=len(units); M=len(tr)
    U=[collections.Counter(toks(u['t'])) for u in units]
    S=[collections.Counter(toks(s['testo'])) for s in tr]
    df=collections.Counter()
    for c in U: df.update(set(c))
    idf={t:math.log(1+N/df[t]) for t in df}
    sim=np.zeros((N,M))
    for i,u in enumerate(U):
        tot=sum(idf[t] for t in u)+1e-9
        for j,s in enumerate(S):
            sc=0.0
            for t in u:
                if t in s: sc+=idf[t]
                elif j+1<M and t in S[j+1]: sc+=0.5*idf[t]
            sim[i,j]=sc/ (tot**0.5)
    # monotone DP
    NEG=-1e9; D=np.full((N,M),NEG); B=np.zeros((N,M),int)
    D[0]=sim[0]
    for i in range(1,N):
        pm=np.maximum.accumulate(D[i-1]); arg=np.zeros(M,int); best=0
        for j in range(M):
            if D[i-1,j]>=D[i-1,best]: best=j
            arg[j]=best
        D[i]=pm+sim[i]-0.02; B[i]=arg
    j=int(np.argmax(D[-1])); path=[j]
    for i in range(N-1,0,-1):
        j=B[i,j]; path.append(int(j))
    path=path[::-1]
    return path,sim
if __name__=='__main__':
    units=json.load(open('units.json')); tr=json.load(open('trasc.json'))
    path,sim=align(units,tr)
    json.dump(path,open('path.json','w'))
    for i in range(0,len(units),6):
        j=path[i]; print(i,round(tr[j]['inizio']),round(sim[i,j],2),'|',units[i]['t'][:55],'|',tr[j]['testo'][:70])
