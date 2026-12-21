import sys, re, json
sys.path.insert(0,'/tmp/w/build')
import content as K, timing, assemble as A
from pieces import VOCI, sentences
TL={n:(s,d) for n,s,d in json.load(open('/tmp/w/build/out/Psicologia_Lez1_Parte1_1080p_timeline.json'))}
FIX=[(r'\bIntrozione\b','Introduzione'),(r'\bscien umane\b','scienze umane'),(r'\bmulticausale\b','multi-causale'),(r'\bpsologia\b','psicologia')]
def fix(t):
    for a,b in FIX: t=re.sub(a,b,t,flags=re.I)
    return t
DROP=re.compile(r"^(um|mm|uh|mm-hmm|oh|perra|lintera)\W*$",re.I)
def ok(t): return not re.search(r'[\u0400-\u04ff]',t) and not DROP.match(t.strip())
def vt(t): return '%02d:%02d:%06.3f'%(t//3600,t%3600//60,t%60)
def chunks(text,maxc=78):
    out=[];cur=''
    for w in text.split():
        if cur and len(cur)+1+len(w)>maxc: out.append(cur);cur=w
        else: cur=(cur+' '+w).strip()
    if cur: out.append(cur)
    return out
def tcues(c0,c1,start):
    C=[]
    for s in K.SEG:
        if s['inizio']<c0-0.05 or s['inizio']>=c1: continue
        t=s['testo'].strip()
        if not ok(t): continue
        t=fix(t); t=t[0].upper()+t[1:]
        ch=chunks(t); a=s['inizio']; b=min(s['fine'],c1); tot=sum(map(len,ch)); x=a
        for c in ch:
            d=(b-a)*len(c)/tot; C.append((x-c0+start,x+d-c0+start,c)); x+=d
    return C
def vcues(v,lead,start):
    S=sentences(VOCI[v]); bl=[]
    for s in S: bl+=chunks(s)
    W=timing.wav_words(v,VOCI[v]); tm=timing.align(bl,W)
    return [(lead+a+start,lead+b+start,t) for (a,b),t in zip(tm,bl)]
cues=[]
for pn in A.ORDER:
    st=TL[A.TLNAME[pn]][0]
    if pn=='INTRO': c0,c1=K.cut(0.9,154.5); cues+=tcues(c0,c1,st)
    elif pn in K.PEZZI_PROF: p=K.PEZZI_PROF[pn]; cues+=tcues(p['c0'],p['c1'],st)
    elif pn=='COVER': cues+=vcues('B0_BENVENUTO',0.8,st)
    elif pn=='GLOSS': cues+=vcues('GL_GLOSSARIO',0.8,st)
    elif pn=='RIEPILOGO': cues+=vcues('F_RIPASSO_FINALE',1.6,st)
    elif pn=='MAPPA_M1': cues+=vcues('M1_MAPPA',0.8,st)
    elif pn=='MAPPA_MF': cues+=vcues('MF_MAPPA',0.8,st)
    elif pn=='COMPITI': cues+=vcues('COMPITI',0.8,st)
    elif pn=='VERIFICA': cues+=vcues('V_VERIFICA',2.0,st)
    elif pn.startswith('RIP'): cues+=vcues('P'+pn[3:],1.6,st)
    elif pn.startswith('APP_'): cues+=vcues(K.APPROF[pn[4:]]['voce'],0.8,st)
cues.sort(); out=['WEBVTT','']
for i,(a,b,t) in enumerate(cues):
    if i+1<len(cues): b=min(b,cues[i+1][0]-0.02)
    if b-a<0.4: b=a+0.4
    out+=[vt(a)+' --> '+vt(b),t,'']
open('/tmp/w/build/out/Psicologia_Lez1_Parte1.vtt','w').write('\n'.join(out)); print(len(cues))
