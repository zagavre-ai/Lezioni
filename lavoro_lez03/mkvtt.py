import json,re,sys
part=int(sys.argv[1]); out=sys.argv[2]
tl=json.load(open(f'timeline_P{part}.json')); plan=json.load(open('plan.json'))
TR=json.load(open('../tr/lez3.json'))
FIX={'merrel':'Merrell','footlocker':'Foot Locker','kanecaron':'kanekalon','accumunati':'accomunati','kanecalon':'kanekalon'}
words=[]
for s_ in TR:
    for i,(t,w) in enumerate(s_['parole']):
        if i==0 or w[:1]==' ': words.append([t,w.strip()])
        else: words[-1][1]+=w
words=[(t,w) for t,w in words if w]
def fx(w):
    k=re.sub(r'\W','',w.lower())
    return FIX.get(k,w)
def vt(t): h=int(t//3600);m=int(t%3600//60);s=t%60;return f'{h:02d}:{m:02d}:{s:06.3f}'
cues=[]
for n,st,l in tl:
    if not n.startswith('PROF'): continue
    k=int(n[4:])-1; keep=plan[str(k)]['keep']; off=0; W=[]
    for a,b in keep:
        for t,w in words:
            if a<=t<b: W.append((st+off+(t-a),fx(w)))
        off+=b-a
    # blocchi
    blk=[];cur=[]
    for i,(t,w) in enumerate(W):
        cur.append((t,w)); txt=' '.join(x[1] for x in cur)
        nxt=W[i+1][0] if i+1<len(W) else t+1
        if len(txt)>=70 or (len(txt)>35 and re.search(r'[.;:?!]$',w)) or nxt-t>0.9 and len(txt)>20 or (cur[-1][0]-cur[0][0])>5.5:
            blk.append(cur);cur=[]
    if cur: blk.append(cur)
    for j,b in enumerate(blk):
        a=b[0][0]; e=(blk[j+1][0][0] if j+1<len(blk) else b[-1][0]+1.0); e=min(e,b[-1][0]+1.2,st+l)
        txt=' '.join(x[1] for x in b)
        if len(txt)>42:
            sp=txt.rfind(' ',0,len(txt)//2+8); txt=txt[:sp]+'\n'+txt[sp+1:]
        cues.append((a,max(e,a+0.8),txt))
open(out,'w').write('WEBVTT\n\n'+''.join(f'{vt(a)} --> {vt(e)}\n{t}\n\n' for a,e,t in cues))
print(len(cues))
