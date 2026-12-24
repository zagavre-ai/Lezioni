import json,re,sys
sys.path.insert(0,'/work/build')
import plan, voices as V
import lesson
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): lesson.build()
from lesson import CLIPS
tl={n:(t,l) for n,t,l in json.load(open('/work/clips/timeline2.json'))}
tr=json.load(open('/work/asr/trasc.json')); S=tr if isinstance(tr,list) else tr['segmenti']
FIX={'Albonio':'Alboino','boino':'Alboino','Exorcitalis':'Exercitalis','Bruna':'brunìa','Raban':'Rabanne','Paglio':'Pallio','paglio':'pallio','clamida':'clamide','glamide':'clamide','glizima':'glizina','corolingia':'carolingia','dignitaro':'dignitario','abbigamento':'abbigliamento','aerenti':'aderenti','bocchia':'borchia','Isria':'Istria','tibiala':'tibialia','Rocum':'Roccum','Scramasax':'scramasax'}
def fix(w):
    m=re.match(r"^(\W*)([\w']+)(\W*)$",w)
    if not m: return w
    a,b,c=m.groups(); return a+FIX.get(b,b)+c
def words(seg):
    W=[];cur=None
    for t,tok in seg['parole']:
        if tok.startswith(' ') or cur is None:
            if cur:W.append(cur)
            cur=[t,tok.strip()]
        else: cur[1]+=tok
    if cur:W.append(cur)
    return W
def ts(s):
    h=int(s//3600); m=int(s%3600//60); return '%02d:%02d:%06.3f'%(h,m,s%60)
cues=[]
def addcues(items):  # items [(t,word)] ordinati
    cur=[]
    for i,(t,w) in enumerate(items):
        cur.append((t,w))
        end=w.rstrip()[-1:] in '.?!' or len(cur)>=11 or (i+1<len(items) and items[i+1][0]-t>1.2) or (len(cur)>=7 and w[-1:] in ',;:')
        if end or i==len(items)-1:
            nxt=items[i+1][0] if i+1<len(items) else t+0.8
            cues.append((cur[0][0],min(nxt-0.05,t+0.9),' '.join(x for _,x in cur))); cur=[]
# pezzi prof
pm={'DI':'intro','D1':'A1','D2a':'A2a','D2b':'A2b','D3a':'A3a','D3b':'A3b','D4':'A4','D5a':'A5a','D5b':'A5b','D6':'A6'}
for d,p in pm.items():
    keeps=plan.piece(p,0,1)[2] if p=='intro' else json.load(open(f'/work/prof/{p}.json'))['keeps']
    t0=tl[d][0]; off=[];acc=0
    for a,b in keeps: off.append((a,b,acc)); acc+=b-a
    it=[]
    for s in S:
        for t,w in words(s):
            for a,b,o in off:
                if a-1e-3<=t<b: it.append((t0+o+(t-a),fix(w))); break
    addcues(it)
# voci Kore
for n,c in CLIPS.items():
    if not c.get('voice'): continue
    k=n if n in tl else None
    # nome timeline
    tname={'COVER':'COV','CINTRO':'CI','COMPITI':'CO'}.get(n, ('A'+n[2:]) if n.startswith('IN') else n)
    if tname not in tl: print('nessun tempo per',n); continue
    vn=c['voice']; txt=V.TXT[vn]
    toks=[(m.group(0),m.end()) for m in re.finditer(r"[\wàèéìòùÀÈÉÌÒÙ'’]+",txt)]
    W=V.words(vn); base=tl[tname][0]+c['lead']
    items=[]; prev=0
    for (tok,e),(t,_) in zip(toks,W):
        nxt=re.match(r"[^\w\s]*",txt[e:]).group(0)
        items.append((base+t,tok+nxt))
    addcues(items)
cues.sort()
out=['WEBVTT','']
for a,b,t in cues:
    if b<=a: b=a+0.5
    out+= [f'{ts(a)} --> {ts(b)}',t,'']
open('/work/consegna/Ideazione_Lez09_Parte1_1080p.vtt','w').write('\n'.join(out))
print(len(cues),'cue')
