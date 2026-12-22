import re,subprocess,numpy as np,sys
V,F=sys.argv[1:3]; SR=16000
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',V,'-vn','-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)
e=np.convolve(x**2,np.ones(400)/400,'same'); thr=np.percentile(e,60)
def ts(s): h,m,x_=s.split(':'); return int(h)*3600+int(m)*60+float(x_)
def fs(t): h,r=divmod(t,3600); m,r=divmod(r,60); return '%02d:%02d:%06.3f'%(h,m,r)
src=open(F).read(); out=['WEBVTT\n']; prev_end=0; n=0
for a,b,txt in re.findall(r'(\d+:\d\d:[\d.]+) --> (\d+:\d\d:[\d.]+)\n(.*?)\n\n',src,re.S):
    c0,c1=ts(a),ts(b); i0=int(max(0,c0-0.8)*SR); seg=e[i0:int((c0+0.8)*SR)]
    if len(seg) and (seg>thr).any():
        on=i0/SR+np.argmax(seg>thr)/SR
        # primo attacco dopo una pausa nella finestra
        c0n=max(prev_end,on-0.03)
        if abs(c0n-c0)<=0.8: c0=c0n; n+=1
    if c1<c0+0.5: c1=c0+0.8
    out.append('%s --> %s\n%s\n'%(fs(c0),fs(c1),txt)); prev_end=c1
open(F,'w').write('\n'.join(out)+'\n'); print('agganciati',n)
