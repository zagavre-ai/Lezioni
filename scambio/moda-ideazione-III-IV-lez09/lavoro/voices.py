import os,json,subprocess,re,wave
VOX='/work/vox'; os.makedirs(VOX,exist_ok=True)
TXT={v['nome']:v['testo'] for v in json.load(open('/work/build/testi_voci.json'))}
def toks(s): return [w for w in re.findall(r"[\wàèéìòùÀÈÉÌÒÙ'’]+",s)]
def norm(w): return re.sub(r"[^a-zàèéìòù0-9]","",w.lower())
def path(n): return f'{VOX}/{n}.wav'
def real(n): return os.path.exists(path(n)) and not os.path.exists(f'{VOX}/{n}.placeholder')
def make_placeholder(n):
    ws=toks(TXT[n]); d=len(ws)*0.40+0.6
    subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i',f'anullsrc=r=48000:cl=mono','-t',f'{d:.2f}','-c:a','pcm_s16le',path(n)],check=True)
    open(f'{VOX}/{n}.placeholder','w').write('1')
def ensure(n):
    if not os.path.exists(path(n)): make_placeholder(n)
    return path(n)
def dur(n):
    ensure(n)
    return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',path(n)],capture_output=True,text=True).stdout)
_wc={}
def words(n):
    """[(t, parola_normalizzata)] della voce: dalla trascrizione se esiste, altrimenti stima"""
    f=f'{VOX}/{n}.words.json'
    if real(n) and os.path.exists(f):
        return [(t,norm(w)) for t,w in json.load(open(f)) if norm(w)]
    ws=toks(TXT[n]); d=dur(n); tot=sum(len(w)+1 for w in ws); t=0.3; out=[]
    for w in ws:
        out.append((t,norm(w))); t+=(len(w)+1)/tot*(d-0.6)
    return out
def find(n,anchor,after=0.0):
    """tempo in cui la voce n comincia a dire 'anchor' (una o più parole) dopo il tempo 'after'"""
    W=words(n); a=[norm(x) for x in anchor.split()]
    for i,(t,w) in enumerate(W):
        if t<after-1e-6: continue
        if all(i+k<len(W) and (W[i+k][1]==x or (len(x)>4 and W[i+k][1][:5]==x[:5])) for k,x in enumerate(a)): return t
    return None
def anchors(n,lst):
    """lst di frasi-àncora in ordine -> tempi (monotoni)"""
    out=[];last=0.0
    for a in lst:
        t=find(n,a,last)
        if t is None:
            t=last+0.5
            print('ANCORA NON TROVATA',n,a)
        out.append(t); last=t+0.2
    return out
