# Fase 1: video pulito del prof: riquadro 4:3 (crop della webcam), audio ripulito, pause oltre 2,5 s accorciate a circa 1 s (taglio dentro il silenzio)
import json,subprocess
L=[l.split() for l in open('/home/user/w/sil.txt')]
v=[float(l[1]) for l in L]; sil=[(v[i],v[i+1]) for i in range(0,len(v)-1,2)]
DUR=1869.032
keep=[];t=0.0;cuts=[]
for a,b in sil:
    if b-a>2.5:
        keep.append((t,a+0.5)); t=b-0.5; cuts.append((round(a+0.5,2),round(b-0.5,2)))
keep.append((t,DUR))
json.dump({'keep':keep,'cuts':cuts},open('cuts.json','w'))
print(cuts)
import os
os.makedirs('cp',exist_ok=True)
lst=[]
for i,(a,b) in enumerate(keep):
    o=f'cp/p{i}.mkv'
    subprocess.run(['ffmpeg','-y','-v','error','-ss',f'{a:.3f}','-t',f'{b-a:.3f}','-i','/home/user/w/in/video.mp4','-vf','crop=184:138:853:340,scale=412:310:flags=lanczos,unsharp=5:5:0.6:5:5:0.0','-af','highpass=f=70,afftdn=nr=6:nf=-45,aresample=48000','-r','30','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-c:a','pcm_s16le','-threads','2',o],check=True)
    lst.append(f"file '{os.path.abspath(o)}'")
open('cp/list.txt','w').write('\n'.join(lst))
subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','cp/list.txt','-c','copy','cam_clean.mkv'],check=True)
