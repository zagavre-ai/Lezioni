import json,re,sys
TL=json.load(open(sys.argv[1])); OUT=sys.argv[2]
tr=json.load(open('/tmp/lez/w/trasc.json'))
CORR={'Cnosso':'Cnosso','Knosso':'Cnosso','Micene':'Micene','tolos':'tholos','Tolos':'Tholos','Akei':'Achei','Acchei':'Achei'}
W=[]
for s in tr:
    for x in s['parole']:
        if x[1].startswith(' ') or not W: W.append([x[0],x[1].strip()])
        else: W[-1][1]+=x[1]
def fix(w):
    for a,b in CORR.items(): w=re.sub(r'\b'+a+r'\b',b,w)
    return w
def ts(t):
    h=int(t//3600);m=int(t%3600//60);s=t%60;return '%02d:%02d:%06.3f'%(h,m,s)
cues=[]
for n,t0,l in TL:
    if not re.fullmatch(r'D\d[abc]?',n): continue
    d=json.load(open(f'out/{n}.json')); rs=d['rs']; acc=0; maps=[]
    for a,b in rs: maps.append((a,b,acc)); acc+=b-a
    words=[]
    for t,w in W:
        for a,b,o in maps:
            if a<=t<b: words.append((t0+o+t-a,fix(w))); break
    blk=[];
    def flush():
        global blk
        if blk:
            txt=' '.join(x[1] for x in blk); e=blk[-1][0]+0.6
            lines=[];cur=''
            for w in txt.split():
                if len(cur)+len(w)+1>42 and cur: lines.append(cur);cur=w
                else: cur=(cur+' '+w).strip()
            lines.append(cur)
            cues.append((blk[0][0],min(e,blk[0][0]+6),'\n'.join(lines[:2]) if len(lines)<=2 else '\n'.join(lines[:2])))
            if len(lines)>2: cues.append((min(e,blk[0][0]+6),e+1.5,'\n'.join(lines[2:4])))
        blk=[]
    for i,(t,w) in enumerate(words):
        if blk and (len(' '.join(x[1] for x in blk))>70 or t-blk[-1][0]>0.9 or (blk[-1][1][-1:] in '.?!' and len(blk)>3)): flush()
        blk.append((t,w))
    flush()

# --- voci Kore
VT={v['nome']:v['testo'] for v in json.load(open('/tmp/lez/voci/testi_voci.json'))}
def dur(n):
    import subprocess
    return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'vox/{n}.wav'],capture_output=True,text=True).stdout)
def voice_for(n):
    if n=='cover': return 'BENV',1.0
    m=re.fullmatch(r'A(\d[ab]?)',n)
    if m: return n,0.8
    if n.startswith('PON'): return 'PONTE',0.3
    if re.fullmatch(r'M\d',n): return n,0.8
    if re.fullmatch(r'R\d',n): return n,0.9
    m=re.fullmatch(r'RF(\d)',n)
    if m: return 'R'+m.group(1),0.8
    if n in('GL','COMPITI'): return n,0.8
    return None
for n,t0,l in TL:
    v=voice_for(n)
    if not v: continue
    vn,off=v; txt=VT[vn]; sents=re.split(r'(?<=[.?!])\s+',txt.strip()); D=dur(vn)
    st=json.load(open(f'vox/{vn}.times.json')) if vn!='BENV' else [0.1,6.47,9.13]
    if len(st)!=len(sents): st=[D*i/len(sents) for i in range(len(sents))]
    for i,se in enumerate(sents):
        a=st[i]; b=st[i+1]-0.05 if i+1<len(st) else D
        words=se.split(); chunks=[];cur=[]
        for w in words:
            if len(' '.join(cur+[w]))>80 and cur: chunks.append(' '.join(cur)); cur=[w]
            else: cur.append(w)
        if cur: chunks.append(' '.join(cur))
        tot=sum(len(c) for c in chunks); x=a
        for c in chunks:
            y=x+(b-a)*len(c)/tot
            ws=c.split(); lines=[];cu=''
            for w in ws:
                if len(cu)+len(w)+1>42 and cu: lines.append(cu);cu=w
                else: cu=(cu+' '+w).strip()
            lines.append(cu)
            cues.append((t0+off+x,t0+off+y,'\n'.join(lines))); x=y
cues.sort(); out=['WEBVTT','']
for i,(a,b,t) in enumerate(cues):
    if i+1<len(cues): b=min(b,cues[i+1][0]-0.02)
    if b-a<0.3: b=a+0.3
    out+= [ts(a)+' --> '+ts(b),t,'']
open(OUT,'w').write('\n'.join(out)); print(len(cues),'cue')
