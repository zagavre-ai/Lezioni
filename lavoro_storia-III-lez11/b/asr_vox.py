# trascrive le voci Kore (word-level) una volta sola: uso asr_vox.py file1.wav file2.wav ... -> work/asr/NOME.json
import os,sys,json,subprocess
import numpy as np, sherpa_onnx
D='/tmp/asr';M='sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8';P=f'{D}/{M}/'
os.makedirs('/home/user/w/work/asr',exist_ok=True)
rec=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=P+'encoder.int8.onnx',decoder=P+'decoder.int8.onnx',joiner=P+'joiner.int8.onnx',tokens=P+'tokens.txt',model_type='nemo_transducer',num_threads=4)
for f in sys.argv[1:]:
    nome=os.path.splitext(os.path.basename(f))[0]; out=f'/home/user/w/work/asr/{nome}.json'
    if os.path.exists(out) and os.path.getmtime(out)>os.path.getmtime(f): continue
    a=subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True,check=True).stdout
    x=np.frombuffer(a,np.int16).astype(np.float32)/32768
    words=[];txt=[]
    # blocchi da 25 s agganciati al punto più silenzioso
    t=0;N=len(x)
    while t<N:
        e=min(N,t+16000*25)
        if e<N:
            seg=x[e-16000*4:e];w=1600;best=min(range(0,len(seg)-w,800),key=lambda i:float((seg[i:i+w]**2).mean()));e=e-16000*4+best+w//2
        st=rec.create_stream();st.accept_waveform(16000,x[t:e]);rec.decode_stream(st);r=st.result
        cur=None
        for tt,tok in zip(r.timestamps,r.tokens):
            T=t/16000+tt
            if tok.startswith(' ') or cur is None:
                if cur: words.append(cur)
                cur=[round(T,2),tok.strip()]
            else: cur[1]+=tok
        if cur: words.append(cur)
        txt.append(r.text.strip()); t=e
    json.dump({'testo':' '.join(txt),'parole':words,'durata':len(x)/16000},open(out,'w'),ensure_ascii=False)
    print(nome,round(len(x)/16000,1),'s',flush=True)
