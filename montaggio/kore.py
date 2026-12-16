import subprocess, json, os, wave, numpy as np, re
SR=48000
VOX='/work/wt-voci/scambio/alb-cucina-III-IV-lez05/vox/'
SND='/home/user/Lezioni/kit/suoni/'
_g={}
def load(path):
    r=subprocess.run(['ffmpeg','-v','error','-i',path,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True)
    return np.frombuffer(r.stdout,np.float32).copy()
def lufs(path):
    m=subprocess.run(['ffmpeg','-hide_banner','-i',path,'-af','loudnorm=I=-16:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
    j=json.loads(m[m.rfind('{'):m.rfind('}')+1]);return float(j['input_i'])
PLACEHOLDER=set()
def voice(n):
    p=VOX+n+'.wav'
    if not os.path.exists(p):
        PLACEHOLDER.add(n);import json as _j
        t={v['nome']:v['testo'] for v in _j.load(open('/work/wt-voci/scambio/alb-cucina-III-IV-lez05/testi_voci.json'))}.get(n,'x'*60)
        return np.zeros(int(len(t)/14.5*SR),np.float32)
    x=load(p)
    if p not in _g:_g[p]=-16-lufs(p)
    x=x*10**(_g[p]/20)
    pk=np.abs(x).max()
    if pk>0.89:x*=0.89/pk
    f=int(0.03*SR);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);return x
def jingle(n,gain_db=-4):
    x=load(SND+n+'.wav')*10**(gain_db/20);return x
def mix(events,total):
    """events=[(t,array)]"""
    out=np.zeros(int(total*SR)+SR,np.float32)
    for t,x in events:
        i=int(t*SR);out[i:i+len(x)]+=x[:len(out)-i]
    return out[:int(total*SR)]
def savewav(path,x):
    wr=wave.open(path,'wb');wr.setnchannels(1);wr.setsampwidth(2);wr.setframerate(SR);wr.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes());wr.close()
def dur(n):
    return len(voice(n))/SR
def sent_times(name,text):
    """tempo d'inizio di ogni frase del testo, da proporzione di parole sulla trascrizione ASR"""
    j=json.load(open(f'/work/voc/{name}.json'))
    W=[]
    for s in j:
        for t,p in s['parole']:
            if p.startswith(' ') or not W: W.append(t)
    sents=[s.strip() for s in re.split(r'(?<=[.!?])\s+',text) if s.strip()]
    cnt=[len(s.split()) for s in sents];tot=sum(cnt);res=[];c=0
    for s,n in zip(sents,cnt):
        k=min(len(W)-1,int(round(c/tot*len(W))));res.append((s,W[k]));c+=n
    return res
