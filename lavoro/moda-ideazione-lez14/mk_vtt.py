import sys,json,re,subprocess
sys.path.insert(0,'/tmp/w/prod')
from lib import *
import prof_build as PB, contenuto_prof as CP
TL={n:(t,l) for n,t,l in json.load(open(P+'out/timeline_Parte1.json'))}
S=json.load(open('/tmp/w/work/trasc.json'))
REP=[("Controriformo","Controriforma"),("novietà","novità"),("Katrin","catherine"),("sopravvesta","sopravveste"),("Granduchessa","granduchessa"),("rinascimento","Rinascimento"),("manierismo","Manierismo"),("devolversi","evolversi")]
def fix(s):
    for a,b in REP:s=s.replace(a,b)
    return s
def ts(x):
    h=int(x//3600);m=int(x%3600//60);return f'{h:02d}:{m:02d}:{x%60:06.3f}'
cues=[]
for p in CP.PEZZI:
    a,b=PB.piece_times(p);ca,cb=C(a),C(b);t0=TL[p['id']][0]
    for s in S:
        if s['inizio']<a-0.01 or s['fine']>b+0.3:continue
        toks=s['parole'];txt=''.join(t[1] for t in toks).strip()
        # sposta i tempi
        off=0;pos=[]
        for t,w in toks:
            pos.append((len(''.join(x[1] for x in toks[:toks.index([t,w])]).lstrip()),t))
        words=re.findall(r'\S+',txt);chunks=[];cur=''
        for w in words:
            if len(cur)+len(w)+1>76 and cur:chunks.append(cur);cur=w
            else:cur=(cur+' '+w).strip()
        if cur:chunks.append(cur)
        cp=0
        for k,c in enumerate(chunks):
            start=txt.find(c,cp);cp=start+len(c)
            ti=max([tt for ch,tt in pos if ch<=start] or [s['inizio']])
            tj=min([tt for ch,tt in pos if ch>=cp] or [s['fine']])
            tj=max(tj,ti+1.0) if k==len(chunks)-1 else tj
            f=lambda x:t0+PB.PAD+(C(x)-ca)
            cues.append((f(ti),f(min(tj,s['fine'])),fix(c)))
import numpy as np
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',P+'out/Ideazione_Lez14_Parte1_1080p.mp4','-vn','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,dtype='<f4').astype(float)
SR=16000;e=np.convolve(x**2,np.ones(400)/400,'same');thr=np.percentile(e,60)
DS=[(t,t+l) for n,t,l in json.load(open(P+'out/timeline_Parte1.json')) if n.startswith('D')]
cu=[]
for a,b,c in cues:
    i0=int(max(0,a-0.8)*SR);seg=e[i0:int((a+0.8)*SR)]
    if len(seg) and seg[:int(0.5*SR)].mean()<thr*0.5:
        on=i0/SR+np.argmax(seg>thr)/SR
        if -0.5<=on-a<=0.5 and any(t0s+2.5<=a<=t0e-1.0 for t0s,t0e in DS): a=on
    cu.append((a,b,c))
cues=cu
out=['WEBVTT','']
for i,(a,b,c) in enumerate(cues):
    if b-a<0.8:b=a+0.8
    if i+1<len(cues) and b>cues[i+1][0]:b=cues[i+1][0]-0.02
    ls=c if len(c)<=42 else None
    if ls is None:
        m=len(c)//2;j=c.rfind(' ',0,m+8);ls=c[:j]+'\n'+c[j+1:]
    out+= [f'{ts(a)} --> {ts(b)}',ls,'']
open(P+'out/Ideazione_Lez14_Parte1.vtt','w').write('\n'.join(out));print(len(cues))
