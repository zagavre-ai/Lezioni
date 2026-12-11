import os,sys,json,subprocess,numpy as np
import sherpa_onnx
D='/tmp/asr'; M='sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8'
_rec=None;_cfg=None
def init():
    global _rec,_cfg
    if _rec: return
    P=f'{D}/{M}/'
    _rec=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=P+'encoder.int8.onnx',decoder=P+'decoder.int8.onnx',joiner=P+'joiner.int8.onnx',tokens=P+'tokens.txt',model_type='nemo_transducer',num_threads=2)
def words(path):
    init()
    a=subprocess.run(['ffmpeg','-v','error','-i',path,'-vn','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True,check=True).stdout
    x=np.frombuffer(a,np.int16).astype(np.float32)/32768
    cfg=sherpa_onnx.VadModelConfig(); cfg.silero_vad.model=f'{D}/silero_vad.onnx'; cfg.silero_vad.min_silence_duration=0.3; cfg.silero_vad.max_speech_duration=20; cfg.sample_rate=16000
    vad=sherpa_onnx.VoiceActivityDetector(cfg,buffer_size_in_seconds=120)
    out=[]
    def dr():
        while not vad.empty():
            s=vad.front;t0=s.start/16000;st=_rec.create_stream();st.accept_waveform(16000,s.samples);_rec.decode_stream(st);r=st.result
            cur=None
            for t,w in zip(r.timestamps,r.tokens):
                if w.startswith(' ') or cur is None:
                    if cur: out.append(cur)
                    cur=[round(t0+t,2),w.strip()]
                else: cur[1]+=w
            if cur: out.append(cur)
            vad.pop()
    for i in range(0,len(x),512): vad.accept_waveform(x[i:i+512]);dr()
    vad.flush();dr()
    return out
if __name__=='__main__':
    for p in sys.argv[1:]:
        json.dump(words(p),open(p.replace('.wav','.asr.json'),'w'),ensure_ascii=False); print(p)
