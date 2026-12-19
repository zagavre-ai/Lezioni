import sys,os,json,subprocess,re,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
W='/tmp/claude-0/s/068743447086/scratchpad/w/'; B=W+'b/'; OUT=B+'seg/'
meta=json.load(open(B+'meta.json'))
TITLE='La ricerca nelle scienze umane: principi e procedure'
# ---- timeline
def timeline():
    t=0.0; tl=[]
    for i,m in enumerate(meta):
        if i>0: t+=12/30
        tl.append([m['name'],round(t,3),round(m['frames']/30,3)]); t+=m['frames']/30
    return tl
if __name__=='__main__' and sys.argv[1]=='audio':
    tl=timeline(); import scenes
    parts=[]
    for i,m in enumerate(meta):
        if i>0: parts.append(np.zeros(19200,np.float32))
        a=np.load(B+f'seg/a{i:02d}.npy')*{'SIGLA':0.5,'SIGF':0.75}.get(m['name'],1.0); parts.append(a)
    x=np.concatenate(parts); st=np.stack([x,x],1)
    open(B+'mix.f32','wb').write(st.astype(np.float32).tobytes()); print(len(x)/48000)

def run(c): return subprocess.run(c,shell=True,capture_output=True,text=True)
def concat_video():
    idx=list(range(len(meta))); L=[]
    for i in idx:
        L.append(f"file 'seg/s{i:02d}.mp4'")
        if i+1<len(meta): L.append(f"file 'seg/d{i:02d}.mp4'")
    open(B+'list.txt','w').write("\n".join(L)+"\n")
def mux(final):
    concat_video()
    m=run(f"cd {B} && ffmpeg -v info -y -f f32le -ar 48000 -ac 2 -i mix.f32 -af alimiter=limit=0.89,loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json -f null - 2>&1")
    j=json.loads(m.stdout[m.stdout.rindex('{'):])
    af=f"alimiter=limit=0.89,loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
    r=run(f"cd {B} && ffmpeg -v error -y -f f32le -ar 48000 -ac 2 -i mix.f32 -af '{af},aresample=48000' -c:a aac -b:a 192k -ar 48000 mix.m4a && ffmpeg -v error -y -f concat -safe 0 -i list.txt -i mix.m4a -map 0:v -map 1:a -c:v copy -c:a copy -movflags +faststart {final}")
    print(r.stderr[-500:], j['input_i'])
# ---------- sottotitoli
FIX=[('Heichmann','Eichmann'),('Eichman ','Eichmann '),('Roshers','Rorschach'),('Rorschak','Rorschach'),('Lickert','Likert'),('macchine di inchiostro','macchie di inchiostro'),('Introzione','Introduzione')]
def fixt(t):
    for a,b in FIX: t=t.replace(a,b)
    return t
def ts(s):
    h,r=divmod(s,3600); m,r=divmod(r,60); return '%02d:%02d:%06.3f'%(h,m,r)
def vtt(path):
    tl={n:(t,d) for n,t,d in timeline()}
    SEG=json.load(open(W+'L15_tr.json')); cues=[]
    for m in meta:
        t0=tl[m['name']][0]
        if m['piece']:
            name,s,e,iv=m['piece']
            from prof import split_cfg
            parts=split_cfg([tuple(x) for x in iv]); cum=[];c=0
            for x,y,_ in parts: cum.append(c); c+=round((y-x)*30)
            def loc(t):
                for k,(x,y,_) in enumerate(parts):
                    if x-1e-6<=t<=y+1e-6: return (cum[k]+(t-x)*30)/30
                return None
            for sg in SEG:
                a=loc(sg['inizio']);b=loc(sg['fine'])
                if a is None or b is None: continue
                txt=fixt(sg['testo'].strip())
                # spezza in righe di max 80 caratteri
                words=txt.split(); lines=[];cur=''
                for w in words:
                    if len((cur+' '+w).strip())>80: lines.append(cur);cur=w
                    else: cur=(cur+' '+w).strip()
                if cur: lines.append(cur)
                cues.append((t0+a,t0+b+0.2,'\n'.join(lines[:2]) if len(lines)<=2 else '\n'.join(lines)))
        elif m.get('voice'):
            import scenes; v=scenes.Voce(m['voice']); lead=0.8 if m['kind']!='dark' else 1.0
            sents=[x.strip() for x in re.split(r'(?<=[.?!])\s+',v.text) if x.strip()]
            tot=sum(len(x) for x in sents); cur=lead
            for x in sents:
                d=(v.dur)*len(x)/tot
                cues.append((t0+cur,t0+cur+d,x)); cur+=d
    cues.sort()
    with open(path,'w') as f:
        f.write('WEBVTT\n\n')
        for a,b,t in cues: f.write(f'{ts(a)} --> {ts(b-0.02)}\n{t}\n\n')
    return len(cues)

if __name__=='__main__' and len(sys.argv)>1:
    if sys.argv[1]=='mux': mux(sys.argv[2])
    if sys.argv[1]=='vtt': print(vtt(sys.argv[2]))
    if sys.argv[1]=='tl': json.dump(timeline(),open(sys.argv[2],'w'))
