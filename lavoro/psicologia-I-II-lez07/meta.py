# -*- coding: utf-8 -*-
import json,re,sys;sys.path.insert(0,'/tmp/w/b')
W='/tmp/w';M=json.load(open(f'{W}/asm_meta.json'));N=json.load(open(f'{W}/asm_n.json'))
S=dict(zip(M['ordine'],M['start']))
TL=[]
nm={'SIGLA':'SG','COVER1':'CV','ARGOMENTI':'AR','end':'D9','intro':'D1','t1':'D2','t2a':'D3','t2b':'D4','t3a':'D5','t3b':'D6','t4':'D7','GLOSSARIO':'GL','RIPASSO_FINALE':'RF','QV':'QV','SIGLAFIN':'FI','COMPINTRO':'CI','COMPITI':'CP'}
for k in M['ordine']:
    n=nm.get(k)
    if k.startswith('TIT'): n='T'+k[3:]
    elif re.fullmatch(r'Q\d',k): n=k
    elif k.startswith('PIL'): n='P'+k[3:]
    elif k.startswith('AP'): n='A'+k[2]
    elif k.startswith('MAP'): n='M'+k[3:]
    TL.append([n,round(S[k],3),round(N[k]/30,3)])
json.dump(TL,open(f'{W}/timeline_Parte1.json','w'))
# sottotitoli: voce del docente, termini corretti
tr=json.load(open(f'{W}/trasc.json'));P=json.load(open(f'{W}/pieces.json'))
FIX=[(r'\b[Jj]er[oó]n\b|\bGer[oó]n\b|\bJeron\b','Jerome'),(r'\bBr[uü]+nn?er\b|\bBrunner\b','Bruner'),(r'\bDescarte\b|\bCartes[ie]o\b','Cartesio'),(r'\bmeta cognizione\b|\bmetà cognizione\b|\bMeta cognizione\b','metacognizione'),(r'\bJosef Novak\b|\bJosef\b','Joseph'),(r'\bmethodos\b','méthodos'),(r'\bapprendistribuito\b','apprendimento distribuito'),(r'\bzvista\b','svista'),(r'\bguro\b','guru'),(r'\bfidabilità\b','affidabilità')]
def fix(t):
    for a,b in FIX: t=re.sub(a,b,t)
    return re.sub(r'\s+',' ',t).strip()
def tmap(n,t):
    acc=0.0
    for a,b in P[n]:
        if t<=b: return acc+max(0,t-a)
        acc+=b-a
    return acc
def ts(s): h,r=divmod(s,3600);m,r=divmod(r,60);return '%02d:%02d:%06.3f'%(h,m,r)
PIECES={'intro':(0,70.2),'t1':(72.3,605.4),'t2a':(606,764.5),'t2b':(835.5,1098.3),'t3a':(765,832.6),'t3b':(1099.8,1289.2),'t4':(1289.7,1505.6),'end':(1506.2,1608.4)}
cues=[]
for n,(a,b) in PIECES.items():
    base=S[n]
    for sg in tr:
        if sg['inizio']<a or sg['fine']>b: continue
        # parole -> parole intere
        ws=[];cur=None
        for t,p in sg['parole']:
            if p.startswith(' ') or cur is None:
                if cur: ws.append(cur)
                cur=[t,p.strip()]
            else: cur[1]+=p
        if cur: ws.append(cur)
        ws=[w for w in ws if w[1] and w[1] not in ('.',',','?','!',';',':')]
        grp=[];g=[]
        for w in ws:
            g.append(w)
            txt=' '.join(x[1] for x in g)
            if len(txt)>=70 or (w[1].endswith(('.','?','!')) and len(txt)>25): grp.append(g);g=[]
        if g: grp.append(g)
        for g in grp:
            s0=base+tmap(n,g[0][0]);s1=base+tmap(n,min(g[-1][0]+0.6,sg['fine']+0.1))
            t=fix(' '.join(x[1] for x in g))
            t=re.sub(r'\s+([,.;:?!])',r'\1',t)
            if len(t)>42:
                sp=t.rfind(' ',0,len(t)//2+8);t=t[:sp]+'\n'+t[sp+1:]
            cues.append((s0,s1,t))
cues.sort();out=['WEBVTT','']
for i,(a,b,t) in enumerate(cues):
    if i+1<len(cues): b=min(b,cues[i+1][0]-0.02)
    if b-a<0.8: b=a+0.8
    out+= [f'{ts(a)} --> {ts(b)}',t,'']
open(f'{W}/Psicologia_Lez7_Parte1_1080p.vtt','w').write('\n'.join(out));print(len(cues),'cue')
