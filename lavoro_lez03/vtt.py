# sottotitoli .vtt del video finale: docente (trascrizione) + voce Kore (testi a schermo), tempi del montaggio
import sys,json,re
sys.path.insert(0,'/home/user/w/b')
import scenes,cfg
from screen import scr
N=sys.argv[1];B='/home/user/w/b'
plan=json.load(open(B+'/plan.json'));PI=plan['PI']
cs={c:(t,d) for c,t,d in json.load(open(B+f'/clipstart_P{N}.json'))}
S=json.load(open('/home/user/w/tr/trasc.json'))
CUT=(910.86,911.50)
def clean(t): return t-(CUT[1]-CUT[0]) if t>=CUT[1] else min(t,CUT[0])
FIX=[('Bombix','Bombyx'),('Innanzitut ','Innanzitutto '),('Antherea','Antheraea'),('bombicis','bombycis'),('banyans','bassiana')]
def fix(s):
    for a,b in FIX: s=s.replace(a,b)
    return s
def words(seg):
    W=[];cur=None
    for t,w in seg['parole']:
        if w.startswith(' ') or cur is None:
            if cur: W.append(cur)
            cur=[t,w.strip()]
        else: cur[1]+=w
    if cur: W.append(cur)
    return W
def ts(x): h=int(x//3600);m=int(x%3600//60);s=x%60;return f'{h:02d}:{m:02d}:{s:06.3f}'
cues=[]
def chunk(ws,limit=84,maxd=6.0):
    cur=[];out=[]
    for t,w in ws:
        if cur and (len(' '.join(x[1] for x in cur+[[t,w]]))>limit or t-cur[0][0]>maxd or re.search(r'[.?!]$',cur[-1][1])):
            out.append(cur);cur=[]
        cur.append([t,w])
    if cur: out.append(cur)
    return out
def lines(txt):
    if len(txt)<=42: return txt
    w=txt.split();a='';
    for i,x in enumerate(w):
        if len(a+' '+x)>42 and a: return a+'\n'+' '.join(w[i:])
        a=(a+' '+x).strip()
    return a
for pid,(ps,pe) in PI.items():
    if pid not in cs or pid=='P0' and False: continue
    off=cs[pid][0]
    for seg in S:
        a=clean(seg['inizio']);b=clean(seg['fine'])
        if b<ps or a>pe: continue
        ws=[[clean(t),w] for t,w in words(seg) if ps<=clean(t)<pe]
        for ch in chunk(ws):
            t0=off+ch[0][0]-ps;
            nxt=ws[ws.index(ch[-1])+1][0] if ws.index(ch[-1])+1<len(ws) else ch[-1][0]+0.6
            t1=off+min(nxt,ch[-1][0]+1.2)-ps
            cues.append((t0,t1,lines(fix(' '.join(w for t,w in ch)))))
LEAD={'COP':('INTRO',.8),'AN':None}
def kore(c,voice,lead,texts):
    if c not in cs: return
    st,d,real=scenes.timing(voice,lead);off=cs[c][0]
    for i,(s,du) in enumerate(st):
        if i>=len(texts): break
        t=texts[i]
        # spezza i testi lunghi in blocchi da 84 caratteri
        parts=[];cur=''
        for w in t.split():
            if len(cur+' '+w)>84 and cur: parts.append(cur);cur=w
            else: cur=(cur+' '+w).strip()
        parts.append(cur)
        for k,p in enumerate(parts):
            a=off+s+du*k/len(parts);b=off+s+du*(k+1)/len(parts)-0.05
            cues.append((a,b,lines(p)))
for c,v,l in [('COP','INTRO',.8),('AN1','AN1',.8),('AN2','AN2',.8),('AN3','AN3',.8),('AN4','AN4',.8),('AN5','AN5',.8),('LS1','LS1',.8),('LS2','LS2',.8),('LS3','LS3',.8),
              ('MAP1','MAP1',1.0),('MAP2','MAP2',1.0),('MAP3','MAP3',1.0),('MAP4','MAP4',1.0),('PIL1','PIL1',3.3),('PIL2','PIL2',3.3),('PIL3','PIL3',3.3),('PIL4','PIL4',3.3),
              ('GL1','GL1',.8),('RF1','RF1',3.3),('MF','MF',1.0),('SPIEGONE','SPIEGONE',2.5),('COMPITI','COMPITI',.8)]:
    kore(c,v,l,scr(v))
cues.sort()
with open(B+f'/Chimica_Seta_Parte{N}.vtt','w') as f:
    f.write('WEBVTT\n\n')
    for a,b,t in cues:
        if b<=a: b=a+0.8
        f.write(f'{ts(a)} --> {ts(b)}\n{t}\n\n')
print(len(cues),'sottotitoli')
