import re,json,os,sys,numpy as np,subprocess
from lib import *
S=json.load(open(W+'/../w/trasc.json'))
PL=json.load(open(W+'/plan.json'))
SR=48000
def load(f):
    return np.frombuffer(sh(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-'],text=False).stdout,np.float32) if False else np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32)
_X=None
def X():
    global _X
    if _X is None:_X=load(W+'/clean48.wav')
    return _X
def silences():
    f=W+'/sil.json'
    if os.path.exists(f):return json.load(open(f))
    r=sh(['ffmpeg','-v','info','-i',W+'/clean48.wav','-af','silencedetect=n=-38dB:d=1.2','-f','null','-']).stderr
    a=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',r)];b=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',r)]
    L=list(zip(a,b));json.dump(L,open(f,'w'));return L
def lowest(t0,t1,w=0.12):
    x=X();a=int(max(0,t0)*SR);b=int(t1*SR);ww=int(w*SR);h=int(0.02*SR)
    best=None;bt=t0
    for i in range(a,max(a+1,b-ww),h):
        e=float(np.sqrt(np.mean(x[i:i+ww]**2)))
        if best is None or e<best:best=e;bt=(i+ww/2)/SR
    return bt
def bounds(p,prev_end):
    s0=S[p['seg0']];s1=S[p['seg1']]
    fw=s0['parole'][0][0]
    st=lowest(max(prev_end+0.02,fw-0.8),max(prev_end+0.03,fw-0.15))
    nxt=S[p['seg1']+1]['inizio'] if p['seg1']+1<len(S) else s1['fine']+3
    en=lowest(s1['fine']-0.05,min(s1['fine']+0.7,nxt-0.15))
    return max(0,st),en
def kept(a,b):
    """intervalli sorgente tenuti dopo aver accorciato le pause >1.2 s a 0.6 s"""
    out=[];cur=a
    for s0,s1 in silences():
        if s1<=a or s0>=b:continue
        s0=max(s0,a);s1=min(s1,b)
        if s1-s0>=1.2:
            out.append((cur,s0+0.30));cur=s1-0.30
    out.append((cur,b));return [(x,y) for x,y in out if y>x]
def lmap(R,t):
    acc=0
    for a,b in R:
        if t<=b: return acc+max(0,t-a)
        acc+=b-a
    return acc
if __name__=='__main__':
    prev=0;info={}
    for p in PL:
        a,b=bounds(p,prev);R=kept(a,b);prev=b
        info[p['id']]={'a':a,'b':b,'R':R,'dur':sum(y-x for x,y in R)}
        print(p['id'],round(a,2),round(b,2),'ranges',len(R),'dur',round(info[p['id']]['dur'],1),'tagliato',round(b-a-info[p['id']]['dur'],1))
    json.dump(info,open(W+'/pieces.json','w'))
