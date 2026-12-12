# -*- coding: utf-8 -*-
# Voci Kore: normalizzazione a -16 LUFS, tempi delle frasi (trascrizione), segnaposto per le voci non ancora arrivate.
import json, os, subprocess, re, unicodedata, glob, sys
import numpy as np
TV=json.load(open('/home/user/voci/scambio/moda-chimica-III-IV-lez02/testi_voci.json'))
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def norm(w):
    w=unicodedata.normalize('NFD',w.lower()); return ''.join(c for c in w if c.isalnum())
def frasi(nome):
    t=TV.get(nome)
    if t is None: return None
    return t if isinstance(t,list) else [t]
def prepara(nome):
    """ritorna (wav normalizzato, durata, [inizio frasi]); se manca la voce vera usa un segnaposto muto"""
    os.makedirs('voxn',exist_ok=True); out=f'voxn/{nome}.wav'; cache=f'voxn/{nome}.json'
    src=f'vox/{nome}.wav'; fr=frasi(nome)
    if os.path.exists(src):
        if not os.path.exists(out):
            subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-af','loudnorm=I=-16:TP=-1.5:LRA=7,aresample=48000','-ac','1',out],check=True)
        if not os.path.exists(cache): tempi_asr(out,fr,cache)
        d=json.load(open(cache)); return out,dur(out),d['t'],True
    # segnaposto
    ch=[len(s) for s in fr]; tot=sum(ch); D=tot/15.0+0.6*len(fr)  # ~15 caratteri/s
    t=0; st=[]
    for c in ch: st.append(round(t,2)); t+=c/15.0+0.6
    f=f'voxn/{nome}_ph.wav'
    if not os.path.exists(f): subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i',f'anullsrc=r=48000:cl=mono','-t',f'{D:.2f}',f],check=True)
    return f,D,st,False
def tempi_asr(wav,fr,cache):
    sys.path.insert(0,'/home/user/Lezioni/kit/tools')
    import sherpa_onnx
    from trascrivi import M,D as AD
    P=f'{AD}/{M}/'
    rec=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=P+'encoder.int8.onnx',decoder=P+'decoder.int8.onnx',joiner=P+'joiner.int8.onnx',tokens=P+'tokens.txt',model_type='nemo_transducer',num_threads=2)
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',wav,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
    words=[]
    # a pezzi da 25 s con taglio nei silenzi
    E=np.array([np.sqrt((x[i:i+480]**2).mean()) for i in range(0,len(x)-480,160)])
    a=0
    while a<len(x):
        b=min(len(x),a+16000*25)
        if b<len(x):
            w=E[(b-16000*5)//160:b//160]; b=(b-16000*5)+int(np.argmin(w))*160
        s=rec.create_stream(); s.accept_waveform(16000,x[a:b]); rec.decode_stream(s)
        r=s.result; 
        cur=[]
        for t,tok in zip(r.timestamps,r.tokens):
            if not cur or tok.startswith(' ') or tok.startswith('▁'): cur.append([a/16000+t,tok.replace('▁',' ').strip()])
            else: cur[-1][1]+=tok
        words+=cur; a=b
    seq=[(t,norm(w)) for t,w in words if norm(w)]
    pos=0; st=[]
    for f in fr:
        k=[norm(w) for w in f.split() if len(norm(w))>=3][:3]
        found=None
        for i in range(pos,len(seq)):
            if seq[i][1][:4]==k[0][:4] and all(seq[min(i+j+1,len(seq)-1)][1][:3]==k[j+1][:3] or j>=1 for j in range(min(1,len(k)-1))):
                found=i;break
        if found is None: found=min(pos,len(seq)-1)
        st.append(round(max(0,seq[found][0]-0.1),2)); pos=found+1
    json.dump({'t':st,'words':words},open(cache,'w'))
if __name__=='__main__':
    for n in sorted(TV):
        r=prepara(n); print(n,round(r[1],1),r[3],r[2][:8])
