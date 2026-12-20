import sys; sys.path.insert(0,'/tmp/claude-0/w/build')
from lib import *
import voci as VC, re
import content as C
from content import D, S
sc=json.load(open(B+'/scenes_t.json'))
COR=[("Turkheim","Durkheim"),("Durca","Durkheim"),("Emile","Émile"),("Emil ","Émile "),("Tockville","Tocqueville"),("Tönis","Tönnies"),("Theonis","Tönnies"),("Veda ","Weber "),("Weba","Weber"),("Veba","Weber"),("VEPA","Weber"),("Veva","Weber"),("Beba","Weber"),("Rifredo","Vilfredo"),("Chicego","Chicago"),("George Mail","Georg Simmel"),("Zaniezzi","Znaniecki"),("Comt ","Comte "),("Cont,","Comte,"),("August Comte","Auguste Comte"),("Augus Comte","Auguste Comte")]
def fix(t):
    for a,b in COR: t=t.replace(a,b)
    return t
def words_of(seg):
    W=[];cur='';t0=None
    for t,p in seg['parole']:
        if p.startswith(' ') and cur: W.append((t0,cur)); cur='';t0=None
        if t0 is None: t0=t
        cur+=p.strip() if cur=='' else p
    if cur: W.append((t0,cur))
    return W
def ts(x):
    h,r=divmod(x,3600);m,r=divmod(r,60); return '%02d:%02d:%06.3f'%(h,m,r)
cues=[]
def add_cues(words,tmap,tend):
    # words: [(t,w)] tempi sorgente; tmap: funzione tempo sorgente->finale
    line='';start=None;buf=[]
    def flush(end):
        nonlocal line,start,buf
        if buf: cues.append((tmap(start),min(tmap(end),tmap(start)+6.5),fix(' '.join(buf)))); 
        line='';start=None;buf=[]
    for i,(t,w) in enumerate(words):
        if start is None: start=t
        nxt=words[i+1][0] if i+1<len(words) else tend
        buf.append(w)
        txt=' '.join(buf)
        if len(txt)>=70 or (re.search(r'[.?!]$',w) and len(txt)>25) or nxt-t>0.9 and len(txt)>20:
            flush(min(nxt,t+0.6)+0.0 if False else t+0.5)
    flush(words[-1][0]+0.6 if words else 0)

VOICE_OFF={'01_cover':0.9,'03_argomenti':1.3,'06_AP1':0.9,'11_AP2A':0.9,'13_AP2B':0.9,'18_AP3':0.9,'23_AP4':0.9,'28_AP5':0.9,'07_MAP1':0.9,'14_MAP2':0.9,'19_MAP3':0.9,'24_MAP4':0.9,'29_MAP5':0.9,'33_MAPF':0.9,'08_PIL1':2.6,'15_PIL2':2.6,'20_PIL3':2.6,'25_PIL4':2.6,'30_PIL5':2.6,'31_GLOS':1.4,'32_RIP':2.6,'37_COMP':1.2}
VOICE_OF={'01_cover':'A0_BENVENUTO','03_argomenti':'A1_ARGOMENTI','06_AP1':'AP_T1','11_AP2A':'AP_T2A','13_AP2B':'AP_T2B','18_AP3':'AP_T3','23_AP4':'AP_T4','28_AP5':'AP_T5','07_MAP1':'MAP_T1','14_MAP2':'MAP_T2','19_MAP3':'MAP_T3','24_MAP4':'MAP_T4','29_MAP5':'MAP_T5','33_MAPF':'MAP_FIN','08_PIL1':'PIL_T1','15_PIL2':'PIL_T2','20_PIL3':'PIL_T3','25_PIL4':'PIL_T4','30_PIL5':'PIL_T5','31_GLOS':'GLOSSARIO','32_RIP':'RIPASSO_FINALE','37_COMP':'COMPITI'}
BLK={'02_intro':'D0','05_D1':'D1','10_D2A':'D2A','12_D2B':'D2B','17_D3':'D3','22_D4':'D4','27_D5':'D5'}
for s in sc:
    n=s['name']
    if n in BLK:
        blk=BLK[n]; d0=D[blk]; a=d0['a']
        ws=[]
        for seg in S:
            if seg['inizio']>=a-0.3 and seg['fine']<=d0['b']+0.3: ws+=words_of(seg)
        add_cues(ws,lambda t,blk=blk,T0=s['t0']:T0+C.tp(blk,t),d0['b'])
    elif n in VOICE_OF:
        vn=VOICE_OF[n]; txt=VC.V[vn]; sents=re.findall(r'[^.?!]+[.?!]',txt)
        vf=B+f'/vox/{vn}.wav'; d=dur(vf) if os.path.exists(vf) else len(txt.split())/2.45+0.6
        ct=cue_times(txt,[' '.join(x.split()[:4]) for x in sents],d,vf if os.path.exists(vf) else None)
        for i,x in enumerate(sents):
            a=ct[i]; b=ct[i+1]-0.05 if i+1<len(sents) else d
            parts=[];cur=''
            for w in x.strip().split():
                if len(cur)+len(w)>82: parts.append(cur);cur=w
                else: cur=(cur+' '+w).strip()
            if cur: parts.append(cur)
            tot=sum(len(p) for p in parts); tt=a
            for p in parts:
                te=tt+(b-a)*len(p)/tot; cues.append((s['t0']+VOICE_OFF[n]+tt,s['t0']+VOICE_OFF[n]+te,p)); tt=te
cues.sort()
out=['WEBVTT\n']
for i,(a,b,t) in enumerate(cues):
    w=t.split();l1='';l2=''
    for x in w:
        if len(l1)+len(x)<=42 and not l2: l1=(l1+' '+x).strip()
        else: l2=(l2+' '+x).strip()
    out.append(f'{ts(a)} --> {ts(b)}\n{l1}'+(f'\n{l2}' if l2 else '')+'\n')
open(B+'/Scienze_umane_Lez10_Parte1_1080p.vtt','w').write('\n'.join(out))
print(len(cues),'sottotitoli')
