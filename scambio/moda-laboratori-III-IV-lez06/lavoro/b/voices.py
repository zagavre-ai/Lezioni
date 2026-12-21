import os,re,json,subprocess,wave,struct
W='/home/user/w'; VOX=f'{W}/vox'; os.makedirs(VOX,exist_ok=True)
VT={v['nome']:v['testo'] for v in json.load(open(f'{W}/cont/testi_voci.json'))}
def split_sent(t): return [s.strip() for s in re.split(r'(?<=[\.\?\!;])\s+',t) if s.strip()]
def placeholder(n):
    f=f'{VOX}/{n}.wav'
    if os.path.exists(f): return f
    d=len(VT[n].split())/2.55+0.5
    subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i',f'anullsrc=r=48000:cl=mono','-t',f'{d:.2f}',f],check=True)
    return f
def vdur(n):
    f=placeholder(n)
    return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def beats(n,lead=0.6):
    """[inizio,fine] di ogni frase, relativi all'inizio della scena (voce parte a `lead`).
       Con i tempi parola per parola (vox/N.words.json) sono quelli veri; altrimenti proporzionali."""
    S=split_sent(VT[n]); d=vdur(n)
    wj=f'{VOX}/{n}.beats.json'
    if os.path.exists(wj):
        b=json.load(open(wj)); return [[lead+x,lead+y] for x,y in b]
    tot=sum(len(s) for s in S); t=0.15; out=[]
    for s in S:
        l=(d-0.3)*len(s)/tot; out.append([lead+t,lead+t+l]); t+=l
    return out
