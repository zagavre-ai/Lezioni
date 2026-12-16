import json,subprocess
from clips import SRC
P=json.load(open('plan.json'))
for k in range(7):
    keep=P[str(k)]['keep']; n=len(keep)
    f=[f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[a{i}]" for i,(a,b) in enumerate(keep)]
    f.append(''.join(f'[a{i}]' for i in range(n))+f'concat=n={n}:v=0:a=1[aa]')
    f.append("[aa]volume=-4dB,highpass=f=80,afftdn=nr=6:nf=-45,alimiter=limit=0.9:attack=3:release=50:level=disabled,aresample=48000[ta]")
    subprocess.run(['ffmpeg','-v','error','-y','-i',SRC,'-filter_complex',';'.join(f),'-map','[ta]','-ac','2',f'clip/P{k+1}.wav'],check=True)
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'out/PROF{k+1}.wav'],capture_output=True,text=True).stdout)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'clip/P{k+1}.wav','-t',f'{d:.3f}','-ar','48000','-ac','2','-af','apad','-t',f'{d:.3f}',f'out/PROF{k+1}.wav'],check=True)
    print('ok',k+1,flush=True)
