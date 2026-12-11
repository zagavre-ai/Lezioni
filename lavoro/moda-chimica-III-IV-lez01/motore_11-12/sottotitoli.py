import sys,re,json; sys.path.insert(0,'/tmp/w/build')
from lib import *
from prof import nuovo
CORR=[(r'\bmononumeri\b|\bmonovero\b|\bmono numeri\b','monomeri'),(r'\bpolimetro\b','polimero'),(r'\bbuifunzionali\b','bifunzionali'),(r'\bpiscosa\b','viscosa'),(r'\bpoliessere\b','poliesteri'),(r'\bpoliuritani\b','poliuretani'),
 (r'\bflorogluscina\b','fluoroglucina'),(r'\bcausica\b','caustica'),(r'\bSchwitz\b','Schweitzer'),(r'\bbacco da seta\b','baco da seta'),(r'\bvelo di mammiferi\b','vello di mammiferi'),(r'\banalgicità\b','anallergicità'),
 (r'\btentura\b','tintura'),(r'\bcingere\b','tingere'),(r'\bidossido\b','idrossido'),(r'\bTextile\b','COMITEXTILE'),(r'\bestruzione\b','estrusione'),(r'\babbollitura\b','bollitura'),(r'\bsciogli\b','sciogliere'),(r'\bcupro ammoniacale\b','cuproammoniacale')]
def fix(t):
    for a,b in CORR: t=re.sub(a,b,t,flags=re.I)
    return t
def parole(seg):
    out=[];cur=None
    for t,w in seg['parole']:
        if w.startswith(' ') or cur is None:
            if cur: out.append(cur)
            cur=[t,w.strip()]
        else: cur[1]+=w
    if cur: out.append(cur)
    return out
def blocchi(words,fine):
    """words [(t,parola)] -> blocchi (t0,t1,testo) max 84 car, 2 righe da 42, max 6 s"""
    out=[];cur=[]
    for i,(t,w) in enumerate(words):
        cur.append((t,w)); tx=' '.join(x[1] for x in cur)
        nxt=words[i+1][0] if i+1<len(words) else fine
        if len(tx)>=60 or (tx[-1:] in '.?!;' and len(tx)>25) or (nxt-t>0.8 and len(tx)>30) or nxt-cur[0][0]>5:
            out.append((cur[0][0],min(nxt,cur[0][0]+6.5),tx)); cur=[]
    if cur: out.append((cur[0][0],fine,' '.join(x[1] for x in cur)))
    return out
def righe(tx):
    if len(tx)<=42: return tx
    m=tx.rfind(' ',0,43)
    if m<0: m=tx.find(' ')
    r=[tx[:m],tx[m+1:]]
    return '\n'.join(r)
def ts(t): h=int(t//3600);m=int(t%3600//60);s=t%60;return f'{h:02d}:{m:02d}:{s:06.3f}'.replace('.',',') .replace(',','.')
def vtt(timeline,info,kore,out):
    """timeline [[nome,start,dur]]; info {pid:{keep,t0,t1}}; kore [(t_ass,t_fine,testo)]"""
    cues=[]
    for nm,st,du in timeline:
        if nm in info:
            keep=[tuple(k) for k in info[nm]['keep']]; t0=info[nm]['t0']; t1=info[nm]['t1']
            f=lambda t: st+0.5+nuovo(t,keep)
            ws=[];
            for s in SEGS:
                if s['inizio']>=t0-0.05 and s['fine']<=t1+0.4: ws+=[(a,fix(b)) for a,b in parole(s)]
            for a,b,tx in blocchi(ws,t1): cues.append((f(a),f(b),righe(tx)))
    cues+=[(a,b,righe(tx)) for a,b,tx in kore]
    cues.sort(); res=[]
    for i,(a,b,tx) in enumerate(cues):
        if i+1<len(cues): b=min(b,cues[i+1][0]-0.02)
        if b>a+0.2: res.append(f'{ts(a)} --> {ts(b)}\n{tx}\n')
    open(out,'w').write('WEBVTT\n\n'+'\n'.join(res)); return len(res)
