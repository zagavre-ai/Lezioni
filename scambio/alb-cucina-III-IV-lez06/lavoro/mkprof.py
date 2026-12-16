import json,subprocess,sys,os
E=json.load(open('edl.json')); O='../w/orig.mp4'
def run(k):
    keep=E[k]['keep']; n=len(keep)
    fa=[];fv=[]
    for i,(s,e,t) in enumerate(keep):
        d=e-s
        fa.append(f"[0:a]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={d-0.02:.3f}:d=0.02[a{i}]")
        fv.append(f"[0:v]trim={s:.3f}:{e:.3f},setpts=PTS-STARTPTS[v{i}]")
    fc=';'.join(fa+fv)+';'+''.join(f'[a{i}]' for i in range(n))+f'concat=n={n}:v=0:a=1[ac];'+''.join(f'[v{i}]' for i in range(n))+f'concat=n={n}:v=1:a=0[vc]'
    fc+=";[ac]highpass=f=70,afftdn=nr=8:nf=-48:tn=0,aresample=48000[ao]"
    fc+=";[vc]fps=30,crop=62:62:781:406,scale=290:290:flags=lanczos,hqdn3d=1.2:1.2:2:2,unsharp=5:5:0.9:3:3:0.0,eq=contrast=1.06:saturation=1.1:brightness=0.01,format=yuv420p[vo]"
    open(f'../w/{k}.fc','w').write(fc)
    subprocess.run(['ffmpeg','-v','error','-y','-i',O,'-filter_complex_script',f'../w/{k}.fc','-map','[ao]','-c:a','pcm_s16le',f'../w/{k}_prof.wav','-map','[vo]','-an','-c:v','libx264','-preset','veryfast','-crf','14',f'../w/{k}_tondo.mp4'],check=True)
for k in (sys.argv[1:] or E): run(k); print(k,'ok',flush=True)
