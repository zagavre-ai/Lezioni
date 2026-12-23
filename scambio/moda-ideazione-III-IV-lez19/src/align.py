import json,os,re,difflib,subprocess
from engine import VOX,B
_rec=None
def _load():
    global _rec
    if _rec: return _rec
    import sherpa_onnx
    D='/tmp/asr';M='sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8';P=f'{D}/{M}/'
    _rec=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=P+'encoder.int8.onnx',decoder=P+'decoder.int8.onnx',joiner=P+'joiner.int8.onnx',tokens=P+'tokens.txt',model_type='nemo_transducer',num_threads=4)
    return _rec
def parole(nome):
    """[(t,parola)] dalla voce VOX/nome.wav, con cache"""
    c=f'{B}/asr_{nome}.json'
    if os.path.exists(c): return json.load(open(c))
    import numpy as np
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{VOX}/{nome}.wav','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype('float32')/32768
    r=_load(); st=r.create_stream(); st.accept_waveform(16000,x); r.decode_stream(st); res=st.result
    W=[];cur=None
    for t,tok in zip(res.timestamps,res.tokens):
        if tok.startswith(' ') or cur is None:
            if cur: W.append(cur)
            cur=[round(t,2),tok.strip()]
        else: cur[1]+=tok
    if cur: W.append(cur)
    json.dump(dict(testo=res.text,W=W),open(c,'w'),ensure_ascii=False); return json.load(open(c))
def norm(w): return re.sub(r'[^a-z0-9àèéìòù]','',w.lower())
def inizio_frase(nome,frase,da=0):
    """tempo (s) in cui inizia 'frase' nella voce; None se non trovata"""
    d=parole(nome); W=d['W']; Wn=[norm(w[1]) for w in W]
    words=[norm(w) for w in frase.split() if norm(w)]; k=min(4,len(words)); best=(0,None)
    for j in range(max(0,da),max(0,len(W)-k)+1):
        r=difflib.SequenceMatcher(None,words[:k],Wn[j:j+k]).ratio()
        if r>best[0]+1e-9: best=(r,j)
    return (W[best[1]][0],best[1]) if best[0]>=0.5 else (None,None)
