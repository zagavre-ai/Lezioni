import json,re,sys
sys.path.insert(0,'/home/user/work/build')
exec(open('align.py').read().split('fr=json.load')[0])   # norm, STOP, W, S, stems
fr=json.load(open('frasi_slide.json')); res=json.load(open('allineo_v1.json'))
def cw(t): return [stems(norm(x)) for x in re.findall(r"[\w']+",t) if len(norm(x))>=4 and norm(x) not in STOP]
manual={16,74,85,101,118,133,140,152,0}
ws=[(w[0],stems(w[1]),w[2]) for w in W]
new={}
for r in res:
    j=r['j']
    if j in manual or not r['ancora']: continue
    cs=set(cw(r['testo']))
    if len(cs)<2: continue
    lo=r['t']-1.0; hi=r['t']+45.0
    idx=[k for k,w in enumerate(ws) if lo<=w[0]<=hi]
    N=max(14,len(cs)*3); cand=[]
    for k in idx:
        win=ws[k:k+N]; hit=cs&{x[1] for x in win}
        first=next((x[0] for x in win if x[1] in cs),None)
        if first is not None: cand.append((len(hit),first))
    mx=max([c[0] for c in cand],default=0)
    ok=[c for c in cand if c[0]>=max(2,0.8*mx)]
    best=(mx,min(c[1] for c in ok)) if ok else (0,None)
    if best[1] is not None and best[0]>=max(2,0.5*len(cs)): new[j]=round(best[1]-0.7,2)
print('raffinate',len(new),'su',sum(1 for r in res if r['ancora']))
t=[r['t'] for r in res]; anc=[r['ancora'] for r in res]
chg=[]
for j,v in new.items():
    if abs(v-t[j])>1.0: chg.append((j,round(t[j]),round(v)))
    t[j]=v
print('spostate >1s:',len(chg),chg[:25])
# monotonia
last=0
for j in range(len(res)):
    if anc[j]:
        if t[j]<last-0.01: anc[j]=False
        else: last=t[j]
ia=[j for j in range(len(res)) if anc[j]]; ch=[len(r['testo']) for r in res]; m=len(res)
for a,b in zip(ia,ia[1:]+[None]):
    ta=t[a]; tb=t[b] if b is not None else 3671.0
    mid=list(range(a+1,b if b is not None else m))
    if not mid: continue
    tot=sum(ch[k] for k in range(a,(b if b is not None else m))); acc=ch[a]
    for k in mid: t[k]=round(ta+(tb-ta)*acc/tot,2); acc+=ch[k]
for j,r in enumerate(res): r['t']=t[j]; r['ancora']=bool(anc[j])
json.dump(res,open('allineo.json','w'),ensure_ascii=False,indent=0)
