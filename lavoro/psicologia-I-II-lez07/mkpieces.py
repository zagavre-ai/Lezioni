import json,subprocess
P=json.load(open('pieces.json'))
for n,iv in P.items():
    v=[];a=[]
    for k,(s,e) in enumerate(iv):
        v.append(f"[0:v]trim={s:.3f}:{e:.3f},setpts=PTS-STARTPTS,crop=184:138:874:343,scale=412:310:flags=lanczos,crop=412:310:0:0,unsharp=3:3:0.6,eq=contrast=1.04:saturation=1.05[v{k}]")
        a.append(f"[1:a]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={e-s-0.03:.3f}:d=0.03[a{k}]")
    N=len(iv)
    fc=';'.join(v+a)+';'+''.join(f'[v{k}]' for k in range(N))+f'concat=n={N}:v=1:a=0[vo];'+''.join(f'[a{k}]' for k in range(N))+f'concat=n={N}:v=0:a=1[ao]'
    r=subprocess.run(['ffmpeg','-v','error','-y','-i','lez7.mp4','-i','clean.wav','-filter_complex',fc,'-map','[vo]','-r','30','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',f'pc/{n}_cam.mp4','-map','[ao]','-ar','48000','-ac','1',f'pc/{n}.wav'],capture_output=True,text=True)
    d=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'pc/{n}.wav'],capture_output=True,text=True).stdout.strip()
    dv=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'pc/{n}_cam.mp4'],capture_output=True,text=True).stdout.strip()
    print(n,N,d,dv,r.stderr[-200:])
