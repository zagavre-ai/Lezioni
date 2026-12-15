import json,re,sys
W='/home/user/w/'
part=int(sys.argv[1])
tl={n:(s,d) for n,s,d in json.load(open(W+f'prod/timeline{part}.json'))}
pl=json.load(open(W+'prod/plan.json'));K=json.load(open(W+'prod/keep.json'))['cuts']
def newt(t):return t-sum(min(b,t)-a for a,b in K if a<t)
tr=json.load(open(W+'trasc.json'))
# parole intere con tempo
words=[]
for sg in tr:
    cur='';t0=None
    for t,w in sg['parole']:
        if w.startswith(' ') and cur:words.append((t0,cur.strip()));cur='';t0=None
        if t0 is None:t0=t
        cur+=w
    if cur:words.append((t0,cur.strip()))
FIX={'imbassitura':'imbastitura','invassitura':'imbastitura','imbassire':'imbastire','cuscitura':'cucitura','cusitura':'cucitura','lago':'ago','sdifettatura':'sdifettatura','dispettatura':'sdifettatura','esagome':'sagome','curicino':'cucirino','croquet':'crochet','sopragitto':'sopraggitto','siro':'stiro','stilo':'stiro'}
def fix(w):
    b=w.lower().strip('.,;:!?')
    if b in FIX:
        r=FIX[b];r=r.capitalize() if w[0].isupper() else r
        return w.replace(w.strip('.,;:!?'),r)
    return w
B=pl['NB'];T0=[None]+[B[i+1] for i in range(10)]
def glob_time(t):
    t=newt(t)
    if part==1 and t<B[1]:return tl['COV1'][0]+tl['COV1'][1]-(B[1]-t)-0.4 if False else None
    return t
cues=[]
rng=range(1,7) if part==1 else range(7,11)
def piece_of(tn):
    for k in range(10):
        if B[k+1]-0.01<=tn<B[k+2]-0.01:return k+1
    return None
items=[]
for t,w in words:
    tn=newt(t)
    if part==1 and tn<B[1]:
        # introduzione sopra la copertina
        s,d=tl['COV1'];tp=d-0.4-B[1]
        items.append((s+tp+tn,fix(w)));continue
    k=piece_of(tn)
    if k is None or k not in rng:continue
    s,d=tl[f'D{k}'];items.append((s+tn-B[k],fix(w)))
blocks=[];cur=[]
def flush():
    global cur
    if cur:blocks.append(cur);cur=[]
for i,(t,w) in enumerate(items):
    if cur and (t-cur[0][0]>5.5 or len(' '.join(x[1] for x in cur+[(t,w)]))>80 or t-items[i-1][0]>1.0):flush()
    cur.append((t,w))
    if w.endswith(('.','?','!')) and len(' '.join(x[1] for x in cur))>25:flush()
flush()
def ts(s):
    h=int(s//3600);m=int(s%3600//60);return '%02d:%02d:%06.3f'%(h,m,s%60)
out=['WEBVTT','']
for b in blocks:
    txt=' '.join(w for _,w in b);end=min(b[-1][0]+0.9,b[0][0]+6)
    # due righe da max 42
    if len(txt)>42:
        parts=txt.split(' ');l1='';
        for p in parts:
            if len(l1+' '+p)<=42 or not l1:l1=(l1+' '+p).strip()
            else:break
        txt=l1+'\n'+txt[len(l1):].strip()
    out+= [f'{ts(b[0][0])} --> {ts(end)}',txt,'']
open(W+f'cons/Laboratori_Lez2_Parte{part}.vtt','w').write('\n'.join(out))
print(part,len(blocks),'blocchi')
