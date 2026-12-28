import os,json,re,subprocess,unicodedata,numpy as np
from core import *
_rec=None
def _asr():
    global _rec
    if _rec is None:
        import sherpa_onnx
        P=SC+'asr/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/'
        _rec=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=P+'encoder.int8.onnx',decoder=P+'decoder.int8.onnx',joiner=P+'joiner.int8.onnx',tokens=P+'tokens.txt',model_type='nemo_transducer',num_threads=2)
    return _rec
def words_of(wav):
    """parole con tempi (secondi) dalla voce; cache json"""
    c=wav+'.asr.json'
    if os.path.exists(c): return json.load(open(c))
    a=subprocess.run(['ffmpeg','-v','error','-i',wav,'-vn','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True,check=True).stdout
    x=np.frombuffer(a,np.int16).astype(np.float32)/32768
    rec=_asr(); out=[]
    # blocchi da 20 s con sovrapposizione zero (la voce Kore e' pulita)
    B=16000*20
    for o in range(0,len(x),B):
        s=rec.create_stream(); s.accept_waveform(16000,x[o:o+B]); rec.decode_stream(s)
        r=s.result; cur=None
        for t,tok in zip(r.timestamps,r.tokens):
            if tok.startswith(' ') or cur is None:
                if cur: out.append(cur)
                cur=[o/16000+t,tok.strip()]
            else: cur[1]+=tok
        if cur: out.append(cur)
    json.dump(out,open(c,'w'),ensure_ascii=False); return out
def norm(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if unicodedata.category(c)!='Mn'); return re.sub(r'[^a-z0-9]','',w)
def stems(t): return [n[:5] for n in (norm(x) for x in re.findall(r"[A-Za-zÀ-ÿ0-9]+",t)) if len(n)>=3]
def rows_times(rows,words,tot):
    """tempo d'inizio di ogni riga (monotono) allineando le parole della riga a quelle della voce"""
    W=[norm(w)[:5] for _,w in words]; N=len(W); S=len(rows)
    if N==0: return [i*tot/S for i in range(S)]
    sc=np.zeros((S,N),np.float32)
    for i,r in enumerate(rows):
        st=stems(re.sub('<[^>]+>','',r)); m=len(set(st)) or 1; st=set(st)
        hit=np.array([1.0 if w in st else 0.0 for w in W],np.float32); n=int(len(st)*1.6)+4
        cs=np.concatenate([[0],np.cumsum(hit)]); win=cs[np.minimum(np.arange(N)+n,N)]-cs[np.arange(N)]
        sc[i]=np.minimum(win/m,1)*(0.6+0.4*hit)
    dp=np.zeros((S,N),np.float32); bp=np.zeros((S,N),np.int32); dp[0]=sc[0]
    for i in range(1,S):
        f=dp[i-1]; best=-1e9; bi=0
        for p in range(1,N):
            v=f[p-1]
            best-=0.004
            if v>best: best=v; bi=p-1
            dp[i,p]=best+sc[i,p]; bp[i,p]=bi
    p=int(np.argmax(dp[-1])); pos=[p]
    for i in range(S-1,0,-1): p=int(bp[i][p]); pos.append(p)
    pos=pos[::-1]; t=[words[p][0] for p in pos]; t[0]=min(t[0],0.0) if t[0]<0.6 else t[0]
    for i in range(1,S): t[i]=max(t[i],t[i-1]+0.8)
    return t
def prep_voice(name,src_dir):
    """voce Kore -> wav 48k stereo con dissolvenze 30 ms, -16 LUFS; ritorna (path,durata)"""
    o=OUT+'pezzi/V_%s.wav'%name
    if not os.path.exists(o):
        i=src_dir+'/%s.wav'%name
        m=subprocess.run(['ffmpeg','-v','info','-i',i,'-af','loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
        j=json.loads(m[m.rfind('{'):m.rfind('}')+1])
        af="aformat=sample_rates=48000:channel_layouts=stereo,loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true,aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:st=0:d=0.03"%(j['input_i'],j['input_tp'],j['input_lra'],j['input_thresh'],j['target_offset'])
        d=dur(i)
        sh(['ffmpeg','-y','-v','error','-i',i,'-af',af+',afade=t=out:st=%.3f:d=0.03'%(d-0.03),'-c:a','pcm_s16le',o])
    return o,dur(o)
def bed(seconds,path):
    if os.path.exists(path): return path
    f="0.5*sin(2*PI*110*t)+0.35*sin(2*PI*164.81*t)+0.3*sin(2*PI*220*t)+0.2*sin(2*PI*277.18*t)"
    sh(['ffmpeg','-y','-v','error','-f','lavfi','-i',"aevalsrc=(%s)*(0.6+0.4*sin(2*PI*0.11*t))*0.06:s=48000:d=%.2f"%(f,seconds),'-af','aformat=channel_layouts=stereo','-c:a','pcm_s16le',path])
    return path
