import json,os,re,subprocess,numpy as np
from lib import *
from align import norm,toks,match
TV={x['nome']:x['testo'] for x in json.load(open(W+'/../voci/testi_voci.json'))}
VOX=W+'/vox'
def words_of(tokens):
    ws=[];
    for t,w in tokens:
        if w.startswith('▁') or w.startswith(' ') or not ws: ws.append([t,w.replace('▁','').strip()])
        else: ws[-1][1]+=w
    return ws
_rec=None
def asr(f):
    global _rec
    import sherpa_onnx
    D='/tmp/asr';M='sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8';P=f'{D}/{M}/'
    if _rec is None:
        _rec=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=P+'encoder.int8.onnx',decoder=P+'decoder.int8.onnx',joiner=P+'joiner.int8.onnx',tokens=P+'tokens.txt',model_type='nemo_transducer',num_threads=2)
    a=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
    x=np.frombuffer(a,np.int16).astype(np.float32)/32768
    st=_rec.create_stream();st.accept_waveform(16000,x);_rec.decode_stream(st);r=st.result
    return r.text,[[round(t,2),w] for t,w in zip(r.timestamps,r.tokens)]
def info(name):
    """durata e parole con tempo (reali se esiste il wav, altrimenti segnaposto)"""
    txt=TV[name];tw=txt.split()
    f=f'{VOX}/{name}.wav'
    if os.path.exists(f):
        c=f'{VOX}/{name}.asr.json'
        if os.path.exists(c): j=json.load(open(c))
        else:
            tx,tk=asr(f);j={'testo':tx,'words':words_of(tk)};json.dump(j,open(c,'w'),ensure_ascii=False)
        return {'dur':dur(f),'words':j['words'],'real':True,'wav':f}
    d=len(tw)/2.45+0.6
    return {'dur':d,'words':[[0.3+(d-0.6)*i/len(tw),w] for i,w in enumerate(tw)],'real':False,'wav':None}
def marks(name,phrases):
    """tempo (s dall'inizio della voce) in cui comincia ciascuna frase-chiave (nell'ordine)"""
    I=info(name);W_=I['words'];txt=TV[name];out=[];ptr=0
    ttok=txt.split();tn=[norm(x) for x in ttok]
    for ph in phrases:
        pt=[norm(x) for x in ph.split() if norm(x)]
        # posizione nel testo (proporzionale) come ripiego
        pos=None
        for i in range(len(tn)-len(pt)+1):
            if all(tn[i+j]==pt[j] or (len(pt[j])>=5 and tn[i+j][:5]==pt[j][:5]) for j in range(len(pt))) and (i>=(out and out[-1][1]+1 or 0)): pos=i;break
        if pos is None: raise ValueError(f'{name}: frase non trovata: {ph}')
        t=None
        if I['real']:
            wn=[norm(w) for _,w in W_]
            for i in range(ptr,len(wn)-1):
                if match(wn[i],pt[0]) and (len(pt)==1 or match(wn[i+1],pt[1])):
                    t=W_[i][0];ptr=i+1;break
        if t is None:
            k=min(len(W_)-1,int(pos/len(tn)*len(W_)));t=W_[k][0]
            if I['real']:ptr=k+1
        out.append((round(max(0,t-0.08),2),pos))
    return [t for t,_ in out]
