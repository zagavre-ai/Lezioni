import subprocess,numpy as np,json
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','aud.wav','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)/32768
sr=16000; w=sr//50
rms=np.sqrt(np.convolve(x**2,np.ones(w)/w,'same'))[::w]
db=20*np.log10(rms+1e-9)
quiet=db<-33
sil=[];i=0;n=len(quiet)
while i<n:
    if quiet[i]:
        j=i
        while j<n and quiet[j]: j+=1
        if (j-i)*0.02>=1.2: sil.append((i*0.02,j*0.02))
        i=j
    else: i+=1
d=json.load(open('trasc.json'))
words=[(t,p) for s in d for t,p in s['parole']]
out=[]
for a,b in sil:
    prev=[p for t,p in words if t<=a+0.05]
    pw=prev[-1].strip() if prev else ''
    nxt=[p for t,p in words if t>=b-0.3]
    out.append((round(a,2),round(b,2),round(b-a,2),pw,nxt[0].strip() if nxt else ''))
json.dump(out,open('sil.json','w'))
print(len(out),sum(o[2] for o in out))
for o in out[:60]: print(o)
