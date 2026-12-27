import subprocess,re,numpy as np,sys
W='/tmp/lez/work/tmp'
src,out=sys.argv[1],sys.argv[2]; margin=float(sys.argv[3]) if len(sys.argv)>3 else -1.8
def enc_measure(wav,m4a):
    subprocess.run(['ffmpeg','-v','error','-y','-i',wav,'-c:a','aac','-b:a','192k',m4a],check=True)
    r=subprocess.run(['ffmpeg','-nostats','-loglevel','info','-i',m4a,'-af','ebur128=peak=true:framelog=info','-f','null','-'],capture_output=True,text=True).stderr
    fr=[]
    for l in r.splitlines():
        if ' t: ' in l and 'FTPK:' in l:
            t=float(re.search(r' t: ([\d.]+)',l).group(1)); m=re.search(r'FTPK:\s*(-?[\d.inf]+)\s+(-?[\d.inf]+)',l)
            a=[float(x.replace('-inf','-200')) for x in m.groups()]; fr.append((t,max(a)))
    I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]); P=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1])
    return fr,I,P
x=np.fromfile(src,np.float32).reshape(-1,2) if src.endswith('.f32') else None
if x is None:
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-ac','2','-ar','48000','-f','f32le',W+'/cur.f32'],check=True); x=np.fromfile(W+'/cur.f32',np.float32).reshape(-1,2)
for it in range(4):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','pipe:0',W+'/cur.wav'],input=x.tobytes(),check=True)
    fr,I,P=enc_measure(W+'/cur.wav',W+'/cur.m4a'); print('iter',it,'LUFS',I,'TP',P,flush=True)
    if P<=-1.0: break
    n=len(x); g=np.zeros(n//4800+2)
    for t,v in fr:
        k=int(round((t-0.05)*10))
        if v>margin and 0<=k<len(g): g[k]=min(g[k],margin-v)
    # min-filter 3 frames e interpolazione
    g2=np.minimum.reduce([np.roll(g,-1),g,np.roll(g,1)])
    tt=np.arange(len(g2))*4800+2400; gg=np.interp(np.arange(n),tt,g2)
    x=(x*(10**(gg/20))[:,None]).astype(np.float32)
open(out,'wb').write(open(W+'/cur.m4a','rb').read()); subprocess.run(['cp',W+'/cur.wav',out.replace('.m4a','.wav')])
print('FINAL',I,P)
