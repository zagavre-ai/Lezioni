import sys,os,json,re
sys.path.insert(0,'.')
import scn,scn2,scn3,scn4,assemble
from vox import TEXTS
import vox
LOG={}
def mk(mod):
    def f(name,html,events,total,layers,**kw):
        LOG[name]=layers; return f'{scn.OUT}/{name}.mp4'
    mod.finish=f
for m in (scn,scn2,scn3,scn4): mk(m)
tl=json.load(open(sys.argv[1])); out=sys.argv[2]
starts={n:(s,d) for n,s,d in tl}
plan={n:fn for n,k,fn in assemble.plan()}
def ts(t):
    h=int(t//3600);m=int(t%3600//60);s=t%60
    return f'{h:02d}:{m:02d}:{s:06.3f}'
def split(txt,t0,t1,maxc=74):
    w=txt.split(); lines=[];cur=''
    for x in w:
        if len(cur)+len(x)+1>maxc and cur: lines.append(cur);cur=x
        else: cur=(cur+' '+x).strip()
    if cur: lines.append(cur)
    chunks=[' / '.join(lines[i:i+2]).replace(' / ','\n') for i in range(0,len(lines),2)]
    tot=sum(len(c) for c in chunks); res=[];t=t0
    for c in chunks:
        d=(t1-t0)*len(c)/tot; res.append((t,t+d,c)); t+=d
    return res
cues=[]
prof=json.load(open('../cues_prof.json'))
PM={'D0':'intro','D1':'A1','D2':'A2','D3':'A3','D4':'A4','D5':'A5','D6':'concl'}
for n,pk in PM.items():
    s0=starts[n][0]
    for c in prof[pk]:
        a,b,t=c[0],c[1],c[2]
        cues+=split(t,s0+a,s0+b)
for n,fn in plan.items():
    if n in PM or n in ('S','SF'): continue
    try: fn()
    except Exception as e: print('skip',n,e); continue
    s0=starts[n][0]; name={'A':'appr','M':'map','R':'pil','Q':'quiz','T':'title','C':'cover'}.get(n[:1],None)
    for key,layers in LOG.items():
        pass
    L=LOG.get(next((k for k in LOG if False),None),None)
    # trova layers della scena corrente (ultimo inserito)
    key=list(LOG)[-1]; layers=LOG[key]
    for wav,off,g in layers:
        b=os.path.basename(wav)[:-4]
        if re.fullmatch(r'tit\d',b):
            k=int(b[3:]); sents=[(0.05,vox.dur_(wav)-0.05)]; txts=[TEXTS['TIT'][k-1]]
        elif b in TEXTS and b not in ('trans','titolo','quiz','repaso'):
            v=vox.get(b); sents=v['sents']; txts=TEXTS[b]
        else: continue
        for (a,bb),t in zip(sents,txts):
            cues+=split(t,s0+off+a,s0+off+bb)
cues.sort()
with open(out,'w') as f:
    f.write('WEBVTT\n\n')
    for i,(a,b,t) in enumerate(cues): f.write(f'{ts(a)} --> {ts(b)}\n{t}\n\n')
print(len(cues),'cue')
