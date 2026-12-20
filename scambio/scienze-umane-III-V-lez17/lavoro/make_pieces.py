import sys,os,json,subprocess,re
sys.path.insert(0,'/home/user/w/b')
import rf,anim,mappe
from numeri_it import converti
VOX='/home/user/w/vox/';OUT='/home/user/w/out/';SL='/home/user/w/slides/';SU='/home/user/Lezioni/kit/suoni/'
TXT={x['nome']:x['testo'] for x in json.load(open('/home/user/w/voci/testi_voci.json'))}
PLACEHOLDER=[]
def sh(c): subprocess.run(c,check=True)
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def voce(n):
    """restituisce (wav normalizzato -16 LUFS con dissolvenze 30 ms, durata)"""
    src=VOX+n+'.wav'; out=OUT+'v_'+n+'.wav'
    if os.path.exists(src):
        if not os.path.exists(out) or os.path.getmtime(out)<os.path.getmtime(src):
            d=dur(src)
            sh(['ffmpeg','-y','-loglevel','error','-i',src,'-af',f'loudnorm=I=-16:TP=-1.5:LRA=11,afade=t=in:st=0:d=0.03,afade=t=out:st={d-0.03:.3f}:d=0.03','-ar','48000','-ac','2',out])
        return out,dur(out)
    PLACEHOLDER.append(n); d=len(TXT[n].split())/2.45
    if not os.path.exists(out): sh(['ffmpeg','-y','-loglevel','error','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t',f'{d:.2f}',out])
    return out,dur(out)
def tempi(n,frasi,vd,off=0.0):
    """istante (s dall'inizio del pezzo) in cui la voce n dice ciascuna frase-chiave (cerca nella trascrizione se c'è, altrimenti proporzione sul testo)"""
    tj=VOX+n+'.json'; t=TXT[n]; res=[]
    if os.path.exists(tj):
        import difflib
        d=json.load(open(tj)); W=[]
        for s in d:
            for tt,w in s['parole']:
                if w.startswith(' ') or not W: W.append([tt,w])
                else: W[-1][1]+=w
        W=[(tt,re.sub(r"[^\wàèéìòù]","",w.lower())) for tt,w in W]
        for f in frasi:
            ws=[re.sub(r"[^\wàèéìòù]","",x.lower()) for x in f.split()][:4]
            best=(0,0)
            for j in range(len(W)):
                sc=difflib.SequenceMatcher(None,ws,[x for _,x in W[j:j+len(ws)]]).ratio()
                if sc>best[0]+1e-9: best=(sc,W[j][0])
            res.append(round(off+best[1],2))
        return res
    for f in frasi:
        i=t.find(f); i=max(i,0); res.append(round(off+vd*i/max(1,len(t)),2))
    return res
def mux(video,audio_parts,d,out):
    """audio_parts: [(wav, offset_s, gain_dB)] -> mp4 con audio di durata d"""
    ins=[];fl=[]
    for k,(w,o,g) in enumerate(audio_parts):
        ins+=['-i',w]; fl.append(f"[{k+1}:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={int(o*1000)}|{int(o*1000)},volume={g}dB[a{k}]")
    fl.append(''.join(f'[a{k}]' for k in range(len(audio_parts)))+f"amix=inputs={len(audio_parts)}:normalize=0,apad,atrim=0:{d:.3f}[ao]")
    sh(['ffmpeg','-y','-loglevel','error','-i',video]+ins+['-filter_complex',';'.join(fl),'-map','0:v','-map','[ao]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000',out])
