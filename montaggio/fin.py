import json,os,sys,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
from lib import *
SR=48000;IT=W+'/items/';PROF={'PI','A1a','A1b','A2a','A2b','A3a','A3b','A4a','A4b'}
def hf(a):
    h=sosfilt(butter(4,4000,'hp',fs=SR,output='sos'),a);l=sosfilt(butter(4,100,'hp',fs=SR,output='sos'),a)
    return 10*np.log10((h**2).sum()/(l**2).sum())
def treble(a,g):
    if g==0:return a
    sf.write('/tmp/_t'+str(os.getpid())+'.wav',a,SR);subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/_t'+str(os.getpid())+'.wav','-af',f'treble=g={g}:f=4000:t=s','-f','f32le','/tmp/_t'+str(os.getpid())+'.raw'],check=True)
    return np.fromfile('/tmp/_t'+str(os.getpid())+'.raw',np.float32)
def agc(a,target=-20.0,win=10.0):
    fl=int(.4*SR);n=len(a)//fl
    if n<2:return a
    r=np.sqrt((a[:n*fl].reshape(n,fl)**2).mean(1))+1e-9;db=20*np.log10(r)
    act=r>0.01;g=np.zeros(n);w=int(win/.4/2)
    for i in range(n):
        lo,hi=max(0,i-w),min(n,i+w+1);m=act[lo:hi]
        g[i]=np.clip(target-(np.median(db[lo:hi][m]) if m.any() else target),-14,8)
    x=(np.arange(n)+.5)*fl;gi=np.interp(np.arange(len(a)),x,g)
    return a*(10**(gi/20)).astype(np.float32)
def main(part,G):
    A=np.load(IT+f'audio{part}.npy');tl=json.load(open(W+f'/tl{part}.json'))['tl']
    pr=[];orig=[]
    for nm,t,d in tl:
        if nm in PROF:
            i,j=int(t*SR),int((t+d)*SR);seg=A[i:j];orig.append(seg.copy())
            seg=agc(treble(seg,G))
            A[i:j]=seg[:j-i];pr.append(A[i:j])
    P=np.concatenate(pr);O=np.concatenate(orig)
    print('timbre prof Parte',part,'originale-pulito',round(hf(O),2),'finale',round(hf(P),2),flush=True)
    np.clip(A,-1,1,out=A);sf.write(IT+f'pre{part}.wav',A,SR,subtype='FLOAT')
    r=subprocess.run(['ffmpeg','-hide_banner','-y','-i',IT+f'pre{part}.wav','-af','loudnorm=I=-16:TP=-2.0:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
    m=json.loads(r[r.rindex('{'):])
    af=f"loudnorm=I=-16:TP=-2.0:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
    subprocess.run(['ffmpeg','-v','error','-y','-i',IT+f'pre{part}.wav','-af',af,'-ar','48000',IT+f'final{part}.wav'],check=True)
    r=subprocess.run(['ffmpeg','-hide_banner','-i',IT+f'final{part}.wav','-af','loudnorm=I=-16:TP=-2.0:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
    m2=json.loads(r[r.rindex('{'):]);print('LUFS',m2['input_i'],'TP',m2['input_tp'],flush=True)
if __name__=='__main__':main(int(sys.argv[1]),float(sys.argv[2]))
