import json,re,math,sys
sys.path.insert(0,'/home/user/work/build')
M='/home/user/work/mat'
F=json.load(open(M+'/frasi.json'))
IM=json.load(open(M+'/imgmap.json'))
# --- pulizia testo
def pulisci(t):
    t=re.sub(r'\bscusatemi,?\s*','',t)
    t=re.sub(r'\b[Ee]h?m\b,?\s*','',t)
    t=t.replace('...',' ').replace('  ',' ')
    t=re.sub(r'\b(\w+)- (?=\w)',lambda m:'',t) if re.search(r'\b\w{1,3}- ',t) else t   # "sca- scacchi"
    t=t.replace('lanna di lana','lana')
    t=re.sub(r'\s+',' ',t).strip()
    return t
# unisci frammenti che finiscono con "..."
S=[]
i=0
while i<len(F):
    x=dict(F[i]);
    while x['testo'].rstrip().endswith('...') and i+1<len(F):
        i+=1;x['testo']=x['testo']+' '+F[i]['testo'];x['t1']=F[i]['t1']
    x['testo']=pulisci(x['testo']);x['src']=i
    S.append(x);i+=1
# spezza frasi troppo lunghe (>38 parole) alla virgola più vicina alla metà
def spezza(x):
    w=x['testo'].split()
    if len(w)<=38: return [x]
    # candidate virgole
    best=None
    for k,ww in enumerate(w[:-6]):
        if ww.endswith(',') and k>=10:
            d=abs(k-len(w)/2)
            if best is None or d<best[0]:best=(d,k)
    if best is None: return [x]
    k=best[1];a=' '.join(w[:k+1]).rstrip(',')+'.';b=' '.join(w[k+1:]);b=b[0].upper()+b[1:]
    tm=x['t0']+(x['t1']-x['t0'])*(k+1)/len(w)
    return [dict(x,testo=a,t1=tm),dict(x,testo=b,t0=tm)]
S2=[]
for x in S:S2+=spezza(x)
S=S2
for k,x in enumerate(S):x['i']=k
print(len(S),'frasi',max(len(x['testo'].split()) for x in S),file=sys.stderr)
json.dump(S,open(M+'/card_frasi.json','w'),ensure_ascii=False)
