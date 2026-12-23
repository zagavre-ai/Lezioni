import json,subprocess,os,re,sys,unicodedata
sys.path.insert(0,'/home/user/work/build')
import rendi
B='/home/user/work/build'
SU='/home/user/Lezioni/kit/suoni/'
TV=json.load(open('/home/user/work/voci/testi_voci.json'))
TXT={v['nome']:v['testo'] for v in TV}
MATERIA='Ideazione, progettazione e industrializzazione dei prodotti di moda'
def sh(c,**k): return subprocess.run(c,check=True,**k)
def probe_dur(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
def vox(name):
    """percorso della voce: reale se arrivata, altrimenti segnaposto (silenzio della durata stimata)"""
    r=f'{B}/voxreal/{name}.wav'
    if os.path.exists(r): return r,True
    ph=f'{B}/vox_ph/{name}.wav'
    if not os.path.exists(ph):
        n=len(TXT[name].split()); d=round(n/2.45+0.8,2)
        sh(['ffmpeg','-v','error','-y','-f','lavfi','-i',f'anullsrc=r=48000:cl=mono','-t',str(d),'-c:a','pcm_s16le',ph])
    return ph,False
def vdur(name): return probe_dur(vox(name)[0])
def gain_for(path,target=-16.0):
    c=path+'.gain'
    if os.path.exists(c): return float(open(c).read())
    o=subprocess.run(['ffmpeg','-hide_banner','-i',path,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    m=re.findall(r'I:\s+(-?[\d.]+) LUFS',o)
    g=(target-float(m[-1])) if m and float(m[-1])>-60 else 0.0
    g=max(-6,min(14,g)); open(c,'w').write(str(g)); return g
def norm(x): return ''.join(c for c in unicodedata.normalize('NFD',x.lower()) if c.isalnum() or c==' ')
_asr={}
def words(name):
    """[(t,parola)] della voce (ASR se reale, altrimenti proporzionale)"""
    if name in _asr: return _asr[name]
    p,real=vox(name); d=probe_dur(p); toks=TXT[name].split()
    if real:
        j=f'{B}/voxreal/{name}.asr.json'
        if not os.path.exists(j):
            sh(['python3','/home/user/Lezioni/tools/trascrivi.py',p,f'{B}/voxreal/{name}.asr'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        S=json.load(open(j)); W=[];cur=None
        for s in S:
            for t,tok in s['parole']:
                if tok.startswith(' ') or cur is None:
                    if cur: W.append(tuple(cur))
                    cur=[t,tok.strip()]
                else: cur[1]+=tok
        if cur: W.append(tuple(cur))
    else:
        ch=sum(len(t)+1 for t in toks); a=0.35; W=[]; c=0
        for t in toks: W.append((round(a+(d-0.7)*c/ch,3),t)); c+=len(t)+1
    _asr[name]=W; return W
def starts(name,frags):
    """istanti d'inizio (s) di ciascun frammento di testo (in ordine) dentro la voce"""
    W=words(name); txt=TXT[name]; nt=len(txt.split()); out=[]; pos=0
    toks=txt.split()
    for f in frags:
        # indice (in parole) del frammento nel testo
        i=txt.find(f,0 if not out else 0)
        if i<0: raise SystemExit('frammento non trovato: '+f+' in '+name)
        wi=len(txt[:i].split())
        # indice proporzionale nella trascrizione ASR, rifinito sulla prima parola
        k=int(round(wi*len(W)/nt)); fw=norm(f.split()[0])[:4]
        best=min(range(max(0,k-8),min(len(W),k+9)),key=lambda j:(0 if norm(W[j][1]).startswith(fw) else 1,abs(j-k)))
        out.append(max(0.0,W[best][0]-0.15))
    return out
def end_of(name): return vdur(name)
def mix(events,D,out_wav):
    """events: (path,start,gain_db,fade_s)"""
    ins=[];fl=[]
    for i,(p,s,g,f) in enumerate(events):
        ins+=['-i',p]; d=probe_dur(p)
        fl.append(f'[{i}:a]aformat=channel_layouts=stereo,aresample=48000,volume={g}dB,afade=t=in:d={f},afade=t=out:st={max(0,d-f):.3f}:d={f},adelay={int(s*1000)}|{int(s*1000)}[a{i}]')
    if not events:
        sh(['ffmpeg','-v','error','-y','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t',f'{D}','-c:a','pcm_s16le',out_wav]); return
    fc=';'.join(fl)+';'+''.join(f'[a{i}]' for i in range(len(events)))+f'amix=inputs={len(events)}:normalize=0:duration=longest,apad=whole_dur={D},atrim=0:{D}[a]'
    sh(['ffmpeg','-v','error','-y']+ins+['-filter_complex',fc,'-map','[a]','-c:a','pcm_s16le',out_wav])
def finale(plate,audio_wav,D,out,color='white',fin=0.35,fout=0.35):
    vf=f"fade=t=in:st=0:d={fin}:color={color},fade=t=out:st={D-fout:.3f}:d={fout}:color={color},format=yuv420p"
    sh(['ffmpeg','-v','error','-y','-i',plate,'-i',audio_wav,'-vf',vf,'-t',f'{D:.3f}','-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','19','-r','30','-c:a','aac','-b:a','192k','-ar','48000',out])
def voice_events(items):
    """items: (nome,start) -> eventi con gain a -16 LUFS"""
    ev=[]
    for n,s in items:
        p,_=vox(n); ev.append((p,s,gain_for(p),0.03))
    return ev
def jingle(n,start,g=3.0): return (SU+n,start,g,0.02)
