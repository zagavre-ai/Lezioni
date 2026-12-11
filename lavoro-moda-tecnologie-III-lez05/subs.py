import json, re, sys
sys.path.insert(0,'/tmp/claude-0/s/025261202947/scratchpad/lez05/build')
import build_prof as BP
from contenuti import *
R='/tmp/claude-0/s/025261202947/scratchpad/lez05'
TR=json.load(open(f'{R}/build/timeline_raw.json')); off=TR['off']
seg=json.load(open(f'{R}/trasc.json'))
FIX=[(r'\b(Russell|rocel|Rossel|Raschel)\b','Raschel'),(r'tessuti? attrezzo|tessuto-attreccia|tessuto attreccia','tessuti a treccia'),(r'elevasti trasversale','elasticità trasversale'),
 (r'missilini','mistilinei'),(r'\bmalins\b','malines'),(r'\bpizi\b','pizzi'),(r'[Ff]iltratura','feltratura'),(r'ago ?cusc?iti|aguciti|ago cuciti','agocuciti'),
 (r'idroaggigliamento|idroaggliamento|idro aggrovigliamento','idro-aggrovigliamento'),(r'spanlensing|spunlensing','spunlacing'),
 (r'[Pp]eeling|[Pp]ulling','pilling'),(r'\bIC Pilling Box','ICI Pilling Box'),(r'\blunch\b','once'),(r'\bonci\b','once'),
 (r'\bremuse\b','rameuse'),(r'raddriamento ottico|raddrizzamento ottico','raddrizzatrame ottico'),(r'Sick Bolding Syndrome|[Ss]ick [Bb]uilding [Ss]yndrome','sick building syndrome'),
 (r'fisio malato','edificio malato'),(r'ipoacia','ipoacusia'),(r'\bronzi\b','ronzii'),(r'\b81[ -]?2008\b','81/2008'),(r'\b1-208\b','81/2008'),(r"\bl'art\b","LART"),(r'\bSRL\b','s.r.l.'),
 (r'telai rocel','telai Raschel'),(r'polcola','pellicola'),(r'\bsccoppiati\b','scoppiati'),(r'salvittine','salviette'),(r'pannolento','pannolenci'),(r'\bcemos\b|\bcimos\b','cimosa'),(r'\bregato\b','rigato'),
 (r'arrammendarlo','rammendarlo'),(r'\bTutù\b','tutù'),(r'<unk>',' '),(r'\bDP\b','DPI'),(r'sessantue','sessantadue'),(r'\bTelaio Russell\b','telaio Raschel'),(r'\bfina\b','fine')]
def fix(t):
    for a,b in FIX: t=re.sub(a,b,t)
    return t
def ts(t):
    h=int(t//3600); m=int(t%3600//60); s=t%60; return '%02d:%02d:%06.3f'%(h,m,s)
def words(s):
    W=[]
    for t,tok in s['parole']:
        if tok.startswith(' ') or not W: W.append([t,tok.strip()])
        else: W[-1][1]+=tok
    return W
cues=[]
for pid,(i0,i1) in BP.PIECES.items():
    if pid not in off: continue
    f0,f1,iv=BP.kept(pid); o=off[pid]/30
    W=[]
    for s in seg[i0:i1+1]:
        ws=words(s)
        for k,(t,w) in enumerate(ws):
            t_end=ws[k+1][0] if k+1<len(ws) else s['fine']
            W.append((t,t_end,w))
    cur=[]; 
    def flush():
        global cur
        if not cur: return
        txt=fix(' '.join(w for _,_,w in cur)); txt=re.sub(r'\s+([.,;:?!])',r'\1',txt)
        a=o+BP.pt(pid,cur[0][0]); b=o+BP.pt(pid,cur[-1][1]);
        if b-a<0.8: b=a+0.8
        # max 2 righe da 42
        words_=txt.split(); lines=[]; l=''
        for w in words_:
            if len(l)+len(w)+1>42 and l: lines.append(l); l=w
            else: l=(l+' '+w).strip()
        lines.append(l)
        cues.append((a,b,'\n'.join(lines[:2]) if len(lines)<=2 else '\n'.join(lines[:2])+'\n'+'\n'.join(lines[2:])))
        cur=[]
    for t,te,w in W:
        cur.append((t,te,w)); txt=' '.join(x[2] for x in cur)
        if len(txt)>=70 or re.search(r'[.?!]$',w) or (len(txt)>=40 and re.search(r'[,;:]$',w)) or (cur and te-cur[0][0]>5.5): flush()
    flush()
# voci Kore (testi noti): suddivise per frase con tempi proporzionali alla lunghezza
VT={v['nome']:v['testo'] for v in json.load(open(f'{R}/build/testi_voci.json'))}
for p,name,t0,d in TR.get('voci',[]):
    tx=VT.get(name)
    if not tx: continue
    sents=[x for x in re.split(r'(?<=[.?!])\s+',tx) if x]; tot=sum(len(x) for x in sents); c=t0
    for x in sents:
        dd=d*len(x)/tot; ws=x.split(); lines=[]; l=''
        for w in ws:
            if len(l)+len(w)+1>42 and l: lines.append(l); l=w
            else: l=(l+' '+w).strip()
        lines.append(l)
        # al massimo 2 righe per cue: spezza in cue da 2 righe
        for k in range(0,len(lines),2):
            sub=lines[k:k+2]; frac=sum(len(z) for z in sub)/max(1,sum(len(z) for z in lines))
            cues.append((c,c+dd*frac,'\n'.join(sub))); c+=dd*frac
cues.sort()
out=['WEBVTT','']
for a,b,t in cues: out+=[f'{ts(a)} --> {ts(b)}',t,'']
open(sys.argv[1] if len(sys.argv)>1 else f'{R}/build/sub.vtt','w').write('\n'.join(out)); print(len(cues),'cue')
