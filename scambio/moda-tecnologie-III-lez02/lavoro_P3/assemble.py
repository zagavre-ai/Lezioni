import json,subprocess,sys,os,numpy as np,glob
P='/home/user/lez02/p3/';K='/home/user/Lezioni/kit/'
SR=48000;FPS=30
M=json.load(open(P+'slides/manifest.json'))
ARGS=['C1','C2','C3','C4','C5']
FE='-c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -r 30 -g 60 -x264-params scenecut=0'.split()
def run(c): subprocess.run(c,check=True)
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def frames(sec): return round(sec*FPS)
def seqfile(name,states,N):
    # states: [(png, start_sec)] ordered; quantizza a fotogrammi
    L=[];tot=0
    for i,(png,t0) in enumerate(states):
        t1=states[i+1][1] if i+1<len(states) else N/FPS
        n=max(round(t1*FPS)-tot,1) if i+1<len(states) else N-tot
        tot+=n;L.append(f"file '{png}'\nduration {n/FPS:.6f}")
    L.append(f"file '{states[-1][0]}'");open(P+f'sq_{name}.txt','w').write('\n'.join(L));return P+f'sq_{name}.txt'
def fades(N): d=N/FPS;return f"fade=t=in:st=0:d=0.3,fade=t=out:st={d-0.3:.3f}:d=0.3"
def still_piece(name,png,N,states=None):
    out=P+f'pc_{name}.mp4';sf=seqfile(name,states or [(png,0)],N)
    run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',sf,'-vf',f'fps=30,{fades(N)}','-frames:v',str(N)]+FE+['-an',out]);return out
def load_wav(f):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(raw,dtype=np.float32).copy()
def lufs(x):
    import tempfile
    r=subprocess.run(['ffmpeg','-nostats','-f','f32le','-ar','48000','-ac','1','-i','-','-af','ebur128','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode()
    return float(r.split('I:')[-1].split('LUFS')[0])
def write(f,x):
    y=np.clip(x,-1,1);import wave
    w=wave.open(f,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype(np.int16).tobytes());w.close()
# --- voci Kore normalizzate a -16 LUFS
def kore(n):
    x=load_wav(P+f'vox/{n}.wav');g=-16-lufs(x);x=x*10**(g/20)
    # dissolvenza 30 ms
    f=int(.03*SR);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);return x
# --- audio prof: hp + afftdn, poi guadagno comune a -16 LUFS
def prof_audio():
    out={}
    for k in ARGS:
        f=P+f'proc_{k}.wav'
        if not os.path.exists(f): run(['ffmpeg','-v','error','-y','-i',P+f'raw_{k}.wav','-af','highpass=f=70,afftdn=nr=6:nf=-40','-ar','48000','-ac','1',f])
        out[k]=load_wav(f)
    allx=np.concatenate(list(out.values()));g=-16-lufs(allx);print('guadagno prof dB',round(g,2))
    for k in out: out[k]=out[k]*10**(g/20)
    return out,g
if __name__=='__main__':
    pass
