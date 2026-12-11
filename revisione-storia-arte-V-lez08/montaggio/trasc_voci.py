import os, sys, json, subprocess, glob
import numpy as np, sherpa_onnx
D='/tmp/asr'; M='sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8'; P=f'{D}/{M}/'
rec = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=P+'encoder.int8.onnx', decoder=P+'decoder.int8.onnx', joiner=P+'joiner.int8.onnx', tokens=P+'tokens.txt', model_type='nemo_transducer', num_threads=2)
out=json.load(open('/tmp/w/voci_trasc.json'))
for f in sorted(glob.glob('/home/user/Lezioni/scambio/storia-arte-V-lez08/vox/*_R2.wav')):
    a=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True,check=True).stdout
    x=np.frombuffer(a,np.int16).astype(np.float32)/32768
    res=[]
    # a pezzi da 25 s senza VAD per avere tempi
    n=16000*25
    for i in range(0,len(x),n):
        st=rec.create_stream(); st.accept_waveform(16000,x[i:i+n]); rec.decode_stream(st); r=st.result
        res.append(dict(off=i/16000,testo=r.text.strip(),tok=[[round(i/16000+t,2),w] for t,w in zip(r.timestamps,r.tokens)]))
    nome=os.path.basename(f)[:-4]; out[nome]=dict(dur=len(x)/16000,parti=res)
    print(nome,len(x)/16000,flush=True)
json.dump(out,open('/tmp/w/voci_trasc.json','w'),ensure_ascii=False)
