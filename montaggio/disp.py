import json, subprocess, os, numpy as np
from PIL import Image
from slides_index import index
O='out/';D='disp/'
def dur(n): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{O}{n}_v.mp4'],capture_output=True,text=True).stdout)
def fr(n,t,name):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{t:.3f}','-i',f'{O}{n}_v.mp4','-frames:v','1',f'{D}{name}.png'],check=True)
    return f'{D}{name}.png'
def paged(n):
    d=dur(n);res=[];prev=None
    for i in range(int(d)):
        t=i+0.5
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',f'{O}{n}_v.mp4','-frames:v','1','-vf','crop=1700:130:110:150,scale=340:26,format=gray','-f','rawvideo','/tmp/b.raw'],check=True)
        b=np.fromfile('/tmp/b.raw',np.uint8).astype(float)
        if prev is not None and np.abs(b-prev).mean()>6: res.append(t-1.2)
        prev=b
    res.append(d-0.5);return res
pages=[]
pages.append(fr('COP',dur('COP')-0.3,'p000'))
pages.append(fr('ARGS',dur('ARGS')-0.4,'p001'))
SI=index()
c=2
for k in range(1,7):
    pages.append(fr(f'T{k}',dur(f'T{k}')-0.4,f'p{c:03d}'));c+=1
    for s in SI[k]:
        pages.append(fr(f'PROF{k}',s['t0']+s['dur']-0.4,f'p{c:03d}'));c+=1
    for n in (f'AP{k}',f'P{k}'):
        pages.append(fr(n,dur(n)-0.5,f'p{c:03d}'));c+=1
    pages.append(fr(f'Q{k}',4.5,f'p{c:03d}'));c+=1
import make_anim as M
cap={}
def fake(name,html,sc,ev,tot,windows=None): cap[name]=(sc,tot);return tot
M.finish=fake;M.gloss();M.riep()
for n in ('GL','RF'):
    sc,tot=cap[n];pT=sc['pageT']+[tot]
    for i in range(len(sc['pageT'])):
        t=pT[i+1]-0.45 if i<len(sc['pageT'])-1 else tot-1.1
        pages.append(fr(n,t,f'p{c:03d}'));c+=1
pages.append(fr('FT',4.5,f'p{c:03d}'));c+=1
json.dump(pages,open(D+'pages.json','w'));print(len(pages))
