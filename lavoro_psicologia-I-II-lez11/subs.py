import json, re, sys, glob, os
sys.path.insert(0,'/tmp/w/b')
TL=json.load(open('/tmp/w/out/timeline_Parte1.json')); ST={n:(t,d) for n,t,d in TL}
VT={v['nome']:v['testo'] for v in json.load(open('/home/user/Lezioni/scambio/psicologia-I-II-lez11/testi_voci.json'))}
SEG=json.load(open('/tmp/w/trasc.json'))
FIX=[(r'\bJ[ai]cobson\b','Jakobson'),(r'\bJakobson\b','Jakobson'),(r'\b[Bb]atson\b','Bateson'),(r'\b[Pp]alo [Aa]lto\b','Palo Alto'),(r'\b[Pp]alo A\b','Palo Alto'),
 (r'\b(?:[Tt]?assioma|[Ss]ioma|[Ss]oma|[Ss]ioma)\b','assioma'),(r'\bShannon\b','Shannon'),(r'\b[Cc]arl Rogers\b','Carl Rogers'),(r'\bMcLuhan\b','McLuhan'),(r'\bCacc?ioppo\b|\bC?ac?oppo\b','Cacioppo'),(r'\bpsychologi\b','psicologi')]
JUNK=re.compile(r'^(uh|um|see|eh um|okay|¿cómo que sea\?|cloud channel|a sioma|number one)\.?$',re.I)
def fix(t):
    for a,b in FIX: t=re.sub(a,b,t)
    return t
def ts(s): h,r=divmod(s,3600); m,r=divmod(r,60); return '%02d:%02d:%06.3f'%(h,m,r)
def chunks(words,tmax=5.5,cmax=80):
    out=[];cur=[]
    for t,w in words:
        if cur and w.startswith(' '):
            txt=''.join(x for _,x in cur)
            if len(txt)>cmax-12 or (t-cur[0][0]>tmax): out.append(cur);cur=[]
        cur.append((t,w))
    if cur: out.append(cur)
    return out
def wrap(t):
    t=t.strip()
    if len(t)<=42: return t
    mid=len(t)//2; i=t.rfind(' ',0,mid+8); 
    return t[:i].strip()+'\n'+t[i:].strip()
cues=[]
for k in range(0,6):
    nm=f'D0{k}'; 
    if not os.path.exists(f'/tmp/w/b/sc/{nm}.json'): continue
    J=json.load(open(f'/tmp/w/b/sc/{nm}.json')); iv=J['intervals'] if 'intervals' in J else J['intervalli']; a,b=J['a'],J['b']
    def tmap(t):
        o=0
        for s,e in iv:
            if t<s: return o
            if t<=e: return o+t-s
            o+=e-s
        return o
    t0=ST[nm][0]
    for g in SEG:
        if g['inizio']<a-0.02 or g['fine']>b+0.02: continue
        if JUNK.match(g['testo'].strip()): continue
        ws=g['parole']; ws=[(w[0],w[1]) for w in ws]
        for ch in chunks(ws):
            txt=fix(''.join(w for _,w in ch)).strip()
            if not txt or JUNK.match(txt): continue
            s=t0+tmap(ch[0][0]); e=t0+tmap(min(ch[-1][0]+0.5,g['fine']+0.2))
            cues.append((s,max(e,s+0.8),wrap(txt)))
best={}
for f in sorted(glob.glob('/tmp/w/b/sc/vm_*.json'),key=os.path.getmtime):
    nm0=os.path.basename(f)[3:-5]; best[nm0]=f
for nm0,f in best.items():
    for nm,(vn,off,d) in json.load(open(f)).items():
        if nm!=nm0 or nm not in ST: continue
        t0=ST[nm][0]+off; text=VT[vn]
        sents=re.findall(r'[^.!?:]+[.!?:]?\s*',text); pos=0; L=len(text)
        for s_ in sents:
            if not s_.strip(): pos+=len(s_); continue
            a_=t0+d*pos/L; pos+=len(s_); b_=t0+d*pos/L
            words=s_.strip().split(); 
            # spezza in blocchi da ~80 caratteri
            cur=''; 
            parts=[]
            for w in words:
                if len(cur)+len(w)+1>80: parts.append(cur); cur=w
                else: cur=(cur+' '+w).strip()
            if cur: parts.append(cur)
            tot=sum(len(p) for p in parts) or 1; c=0
            for p in parts:
                sa=a_+(b_-a_)*c/tot; c+=len(p); sb=a_+(b_-a_)*c/tot
                cues.append((sa,sb,wrap(p)))
cues=sorted(set(cues))
with open('/tmp/w/out/Psicologia_Lez11_Parte1.vtt','w') as f:
    f.write('WEBVTT\n\n')
    for i,(s,e,t) in enumerate(cues): f.write(f'{i+1}\n{ts(s)} --> {ts(e)}\n{t}\n\n')
print(len(cues),'cue')
