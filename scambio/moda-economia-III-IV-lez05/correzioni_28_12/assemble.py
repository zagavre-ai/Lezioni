import json, subprocess, os, sys
FPS=30
W='/home/user/work/f05/'
SRC='/home/user/work/v05.mp4'
names=['COP','A1','A2','A3','A4','A5','A6','A7','A8']
segs=[(json.load(open(W+f'seg_{n}.json')),n) for n in names]
segs=sorted([(j['ks'],j['ke'],n,j['frames']) for j,n in segs])
total=96711
pos=0  # frame position
parts=[];lst=[]
def run(c): subprocess.run(c,check=True)
k=0
for ks,ke,n,nf in segs:
    n0=round(ks*FPS);n1=round(ke*FPS)
    if n0>pos:
        f=W+f'orig_{k}.mp4';k+=1
        run(['ffmpeg','-v','error','-y','-ss',f'{pos/FPS+0.005:.6f}' if pos else '0','-i',SRC,'-map','0:v','-c','copy','-frames:v',str(n0-pos),'-an',f])
        lst.append(f)
    lst.append(W+f'seg_{n}.mp4'); pos=n1
if pos<total:
    f=W+f'orig_{k}.mp4'
    run(['ffmpeg','-v','error','-y','-ss',f'{pos/FPS+0.005:.6f}','-i',SRC,'-map','0:v','-c','copy','-frames:v',str(total-pos),'-an',f]); lst.append(f)
open(W+'lista.txt','w').write(''.join(f"file '{x}'\n" for x in lst))
run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',W+'lista.txt','-i',SRC,'-map','0:v','-map','1:a','-c','copy','-movflags','+faststart','/home/user/work/f05/v2.mp4'])
print('ok',lst)
