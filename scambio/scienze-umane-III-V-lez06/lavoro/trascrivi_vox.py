import os,json,subprocess
import numpy as np
D='/home/user/work/asr'; M='sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8'
_rec=None
def run(wav,out):
    global _rec
    import sherpa_onnx
    if _rec is None:
        P=f'{D}/{M}/'
        _rec=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=P+'encoder.int8.onnx',decoder=P+'decoder.int8.onnx',joiner=P+'joiner.int8.onnx',tokens=P+'tokens.txt',model_type='nemo_transducer',num_threads=4)
    a=subprocess.run(['ffmpeg','-v','error','-i',wav,'-vn','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True,check=True).stdout
    x=np.frombuffer(a,np.int16).astype(np.float32)/32768
    s=_rec.create_stream(); s.accept_waveform(16000,x); _rec.decode_stream(s)
    r=s.result; words=[]
    for t,tok in zip(r.timestamps,r.tokens):
        if tok.startswith(' ') or not words: words.append([t,tok.strip()])
        else: words[-1][1]+=tok
    json.dump(words,open(out,'w'),ensure_ascii=False)
    return r.text
if __name__=='__main__':
    import sys; print(run(sys.argv[1],sys.argv[2]))
