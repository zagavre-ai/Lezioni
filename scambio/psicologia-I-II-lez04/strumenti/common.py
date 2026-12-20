import os,re,json,subprocess,numpy as np,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
ROOT='/home/user/Lezioni'
W=os.environ.get('W','/tmp/claude-0/s/586711158675/scratchpad/w')
M=os.environ.get('M','/tmp/claude-0/s/586711158675/scratchpad/m')
LES=ROOT+'/scambio/psicologia-I-II-lez04'
FPS=30;SR=48000;SPF=SR//FPS
def sh(c,**k):
    r=subprocess.run(c,capture_output=True,text=True,**k)
    if r.returncode:raise RuntimeError(' '.join(map(str,c))[:300]+'\n'+r.stderr[-800:])
    return r
def fr(t):return int(round(t*FPS))
def rdwav(f,ss=None,d=None):
    c=['ffmpeg','-v','error']+(['-ss','%.4f'%ss,'-t','%.4f'%d] if ss is not None else [])+['-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).copy()
def fade(x,ms=30):
    n=min(len(x)//2,int(SR*ms/1000));x=x.copy()
    if n>0:
        x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n)
    return x
def sents(text):
    return [s.strip() for s in re.split(r'(?<=[.?!])\s+',text.strip()) if s.strip()]
def norm(w):return re.sub(r"[^a-zàèéìòù0-9]","",w.lower())
def voice(name,text):
    """voce Kore: restituisce (array, [(a,b) per frase]) oppure segnaposto (silenzio, tempi stimati)"""
    f='%s/vox/%s.wav'%(LES,name)
    ss=sents(text)
    if not os.path.exists(f):
        t=0.0;sp=[]
        for s in ss:
            d=len(s.split())/2.5+0.35;sp.append((t,t+d-0.1));t+=d
        return np.zeros(int(t*SR),np.float32),sp,True
    c='%s/voxn/%s.npy'%(W,name);j='%s/voxn/%s.json'%(W,name);os.makedirs(W+'/voxn',exist_ok=True)
    if not os.path.exists(c) or os.path.getmtime(c)<os.path.getmtime(f):
        # normalizza a -16 LUFS e trascrivi per i tempi delle frasi
        wv='%s/voxn/%s.wav'%(W,name)
        sh(['ffmpeg','-v','error','-y','-i',f,'-ac','1','-ar',str(SR),'-af','loudnorm=I=-16:TP=-1.5:LRA=11',wv])
        x=rdwav(wv);np.save(c,x)
        sh(['python3',ROOT+'/kit/tools/trascrivi.py',wv,'%s/voxn/%s_tr'%(W,name)])
        segs=json.load(open('%s/voxn/%s_tr.json'%(W,name)))
        words=[]
        for s in segs:
            cur=None
            for t,tk in s['parole']:
                if tk.startswith(' ') or cur is None:
                    if cur:words.append(cur)
                    cur=[t,tk.strip()]
                else:cur[1]+=tk
            if cur:words.append(cur)
        json.dump(words,open(j,'w'))
    x=np.load(c);words=json.load(open(j))
    # allinea le parole dello script con quelle trascritte
    import difflib
    sw=[];idx=[]
    for i,s in enumerate(ss):
        for w in s.split():
            n=norm(w)
            if n:sw.append(n);idx.append(i)
    tw=[norm(w[1]) for w in words]
    sm=difflib.SequenceMatcher(None,sw,tw,autojunk=False);mp={}
    for a,b,n in sm.get_matching_blocks():
        for k in range(n):mp[a+k]=words[b+k][0]
    st=[None]*len(ss);en=[None]*len(ss)
    for k,i in enumerate(idx):
        if k in mp:
            if st[i] is None:st[i]=mp[k]
            en[i]=mp[k]
    # frasi senza corrispondenza: interpola
    sp=[]
    for i in range(len(ss)):
        a=st[i];b=en[i]
        if a is None:a=(sp[-1][1]+0.1) if sp else 0.0;b=a+len(ss[i].split())/2.5
        sp.append((max(0,a-0.05),min(len(x)/SR,b+0.35)))
    # confini: la frase i finisce prima dell'inizio della i+1
    for i in range(len(sp)-1):
        if sp[i][1]>sp[i+1][0]-0.02:sp[i]=(sp[i][0],sp[i+1][0]-0.02)
    return fade(x,30),sp,False
