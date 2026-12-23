import json,re,subprocess,numpy as np,os,sys
sys.path.insert(0,'/tmp/claude-0/s/185325064225/scratchpad/w/b')
from lib import *
seg=json.load(open(W+'/trasc.json'))
# parole con tempo
words=[]
for s in seg:
    cur=None
    for t,pc in s['parole']:
        if pc.startswith(' ') or cur is None:
            if cur: words.append(cur)
            cur=[t,pc.strip()]
        else: cur[1]+=pc
    if cur: words.append(cur)
import soundfile as sf
x,sr=sf.read(W+'/a16.wav'); 
fr=int(0.02*sr); n=len(x)//fr
en0=np.sqrt((x[:n*fr].reshape(n,fr)**2).mean(1)+1e-12); en=np.convolve(en0,np.ones(5)/5,'same'); en3=np.convolve(en0,np.ones(15)/15,'same')
def pause_center(b,lo=1.4,hi=0.05):
    """centro della pausa piu' silenziosa fra b-lo e b-hi (b = inizio frase seguente)"""
    a=int((b-lo)/0.02); z=int((b-hi)/0.02); i=a+int(np.argmin(en3[a:z])); return i*0.02+0.01, en3[i]
def find_phrase(t0,t1,phrase):
    ph=phrase.lower().split()
    ws=[w for w in words if t0<=w[0]<=t1]
    for i in range(len(ws)):
        if all(ws[i+k][1].lower().strip('.,')==ph[k] for k in range(len(ph)) if i+k<len(ws)) : return ws[i][0]
    return None

# ---- silenzi
txt=subprocess.run(['ffmpeg','-v','info','-i',W+'/a16.wav','-af','silencedetect=noise=-30dB:d=1.2','-f','null','-'],capture_output=True,text=True).stderr
ss=[float(v) for v in re.findall(r'silence_start: ([\d.]+)',txt)]; se=[float(v) for v in re.findall(r'silence_end: ([\d.]+)',txt)]
SIL=[]
for a,b in zip(ss,se):
    prev=[w for w in words if w[0]<=a+0.3]
    pw=prev[-1][1] if prev else ''
    ok=pw.endswith(('.','?','!')) or (b-a)>2.5
    SIL.append((a,b,ok,pw))
BOUND=[1.2,166.6,845.09,1174.6,1398.41,2150.44,2503.46,2792.97,3369.2]
cuts=[BOUND[0]]
info=[]
for b in BOUND[1:-1]:
    c,e=pause_center(b); cuts.append(c); info.append((b,c,float(e)))
cuts.append(BOUND[-1])
if __name__=='__main__':
    print('silenzi >1.2 s:'); 
    for s in SIL: print([round(v,2) if isinstance(v,float) else v for v in s])
    for b,c,e in info: print('boundary',b,'cut',round(c,2),'energia',round(e,5))
    json.dump({'cuts':cuts,'sil':SIL},open(W+'/cuts.json','w'))
