import json,subprocess
from clips import SRC
P=json.load(open('plan.json'))
for k in range(7):
    keep=P[str(k)]['keep']; n=len(keep)
    f=[]
    for i,(a,b) in enumerate(keep):
        f.append(f"[0:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[a{i}]")
    f.append(''.join(f'[v{i}][a{i}]' for i in range(n))+f'concat=n={n}:v=1:a=1[vv][aa]')
    f.append("[vv]crop=58:58:781:408,scale=288:288:flags=lanczos,unsharp=5:5:0.8,eq=contrast=1.05:saturation=1.06:brightness=0.01[tv]")
    f.append("[aa]highpass=f=80,afftdn=nr=6:nf=-45,aresample=48000[ta]")
    subprocess.run(['ffmpeg','-v','error','-y','-i',SRC,'-filter_complex',';'.join(f),'-map','[tv]','-r','30','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p',f'clip/tondo{k+1}.mp4','-map','[ta]','-ac','2',f'clip/P{k+1}.wav'],check=True)
    print('ok',k+1,flush=True)
open('clip/.fatto','w').write('1')
