# aggancia l'inizio di ogni blocco all'attacco reale della voce nel video FINALE (come controlla controllo_finale)
import sys,re,subprocess,numpy as np
V,IN,OUT=sys.argv[1:4];SR=16000
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',V,'-vn','-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)
e=np.convolve(x**2,np.ones(400)/400,'same');thr=np.percentile(e,60)
def ts(s):h,m,x_=s.split(':');return int(h)*3600+int(m)*60+float(x_)
def fm(t):
    h,r=divmod(t,3600);m,r=divmod(r,60);return '%02d:%02d:%06.3f'%(h,m,r)
src=open(IN).read();blocks=re.findall(r'(\d+:\d\d:[\d.]+) --> (\d+:\d\d:[\d.]+)\n(.*?)\n\n',src+'\n',re.S)
C=[[ts(a),ts(b),t] for a,b,t in blocks];n=0
for c in C:
    i0=int(max(0,c[0]-0.8)*SR);seg=e[i0:int((c[0]+0.8)*SR)]
    if len(seg)>int(0.5*SR) and seg[:int(0.5*SR)].mean()<thr*0.5 and (seg>thr).any():
        on=i0/SR+np.argmax(seg>thr)/SR; 
        if abs(on-c[0])>0.05: n+=1
        c[0]=on
for i in range(len(C)-1):
    if C[i+1][0]<C[i][1]+0.02:
        C[i][1]=C[i+1][0]-0.02
        if C[i][1]<C[i][0]+0.3: C[i][1]=C[i][0]+0.3; C[i+1][0]=max(C[i+1][0],C[i][1]+0.02)
    if C[i+1][1]<=C[i+1][0]: C[i+1][1]=C[i+1][0]+0.6
out=['WEBVTT','']
for a,b,t in C: out+=[fm(a)+' --> '+fm(b),t,'']
open(OUT,'w').write('\n'.join(out));print(len(C),'blocchi',n,'agganciati')
