import sys,json,re,pickle
sys.path.insert(0,'/tmp/w/b')
from scenes import *
from prof import mapt
prof=pickle.load(open(f'{B}/prof_res.pkl','rb'))
tl=json.load(open(sys.argv[1])); out=sys.argv[2]
start={n:(t,d) for n,t,d in tl}
FIX=[(r'\bKarl Mark\b','Karl Marx'),(r'\bMarks\b','Marx'),(r'\bDavide Riccardo\b','David Ricardo'),(r'\bLeve Ricardo\b','David Ricardo'),(r'\bRiccardo\b','Ricardo'),(r'\bGarity\b','Garraty'),(r'\bGarretti\b','Garraty'),(r'\bplus valore\b','plusvalore'),(r'\bquaternale\b','quaternario'),(r'\bdatistat\b','dati Eurostat'),(r'\bwelfare state\b','Welfare State'),(r'\bMaynar\b','Maynard'),(r'\bkeynes\b','Keynes'),(r'\bKeynesiana\b','keynesiana'),(r'\bbronze\b','bronzea'),(r'\basini in nido\b','asili nido'),(r'\basili inito\b','asili nido'),(r'\bfiudatori\b','feudatari'),(r'\bfeudatori\b','feudatari'),(r'\bTurnover\b','turn over'),(r'\bStem\b','STEM')]
FILL=re.compile(r'^(um|uh|yeah|mm|okay|ok|allora|ecco|beh|cordo|cendo|sì|esatto|easy|la)\W*$',re.I)
cues=[]
def chunks(text,t0,t1):
    w=text.split();lines=[];cur=''
    for x in w:
        if len(cur)+len(x)+1>42 and cur: lines.append(cur);cur=x
        else: cur=(cur+' '+x).strip()
    if cur: lines.append(cur)
    blocks=[lines[i:i+2] for i in range(0,len(lines),2)]
    tot=sum(len(' '.join(b)) for b in blocks) or 1;t=t0
    for b in blocks:
        d=(t1-t0)*len(' '.join(b))/tot; cues.append((t,min(t+d,t1)-0.05,'\n'.join(b)));t+=d
def clean(s):
    for a,b in FIX: s=re.sub(a,b,s)
    return s.strip()
# prof
pc={'INTRO_PROF':0}|{f'PROF{k}':k for k in range(1,5)}
for lab,k in pc.items():
    if lab not in start: continue
    t0=start[lab][0]; r=prof[k]; a,b=__import__('prof').RANGES[k]
    for i in range(a,b+1):
        s=d[i] if False else None
import prof as PF
for lab,k in pc.items():
    t0=start[lab][0]; r=prof[k]; a,b=PF.RANGES[k]
    for i in range(a,b+1):
        sg=PF.d[i]; tx=clean(sg['testo'])
        if FILL.match(tx) or len(tx)<3: continue
        o0=t0+mapt(r['iv'],sg['inizio']); o1=t0+mapt(r['iv'],sg['fine'])
        chunks(tx,o0,o1)
# Kore
LEADS={'COPERTINA':('BENVENUTO',LEAD:=0.9),'ARGOMENTI':('ARGOMENTI',0.9),'GLOSSARIO':('GLOSSARIO',0.9),'RIPASSO_FINALE':('RIPASSO_FINALE',0.9),'COMPITI':('COMPITI',0.9)}
for k in range(1,5):
    LEADS[f'APPROF{k}']=(f'A{k}_APPROF',0.9);LEADS[f'RIPASSO{k}']=(f'P{k}_PILLOLA',3.4)
for n in range(1,5): LEADS[f'MAPPA{n}']=(f'M{n}_MAPPA',0.9)
LEADS['MAPPA_FINALE']=('MAPPA_FINALE',0.9)
for lab,(vn,ld) in LEADS.items():
    if lab not in start: continue
    ss=re.split(r'(?<=[.!?])\s+',VT[vn]); ts=anchor_times(vn,[' '.join(s.split()[:3]) for s in ss]) if False else None
    # tempi per frase: proporzionali ai caratteri sulla durata reale della voce
    D=vdur(vn); tot=sum(len(s) for s in ss); t=start[lab][0]+ld
    for s in ss:
        d_=D*len(s)/tot; chunks(s,t,t+d_); t+=d_
cues.sort()
def ts(x): return '%02d:%02d:%06.3f'%(x//3600,(x%3600)//60,x%60)
with open(out,'w') as f:
    f.write('WEBVTT\n\n')
    for a,b,tx in cues: f.write(f'{ts(a)} --> {ts(max(b,a+0.4))}\n{tx}\n\n')
print(len(cues),'cue')
