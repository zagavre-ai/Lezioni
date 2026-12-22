import json, subprocess, sys
W='/home/user/w'; SRC=f'{W}/m/Lezione 12 - Cappotti.mp4'
P=json.load(open('pezzi.json'))
names=sys.argv[1:] or list(P)
D=220
for n in names:
    iv=P[n]['iv']; vf=[];af=[];vl=[];al=[]
    for k,(a,b) in enumerate(iv):
        vf.append(f"[0:v]trim={a:.4f}:{b:.4f},setpts=PTS-STARTPTS[v{k}]")
        d=b-a
        af.append(f"[0:a]atrim={a:.4f}:{b:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={max(0,d-0.012):.4f}:d=0.012[a{k}]")
        vl.append(f'[v{k}]');al.append(f'[a{k}]')
    fc=';'.join(vf+af)+';'+''.join(vl)+f"concat=n={len(iv)}:v=1:a=0[vv];"+''.join(al)+f"concat=n={len(iv)}:v=0:a=1[aa];"
    fc+=f"[vv]crop=60:60:780:407,hqdn3d=3:3:4:4,scale={D}:{D}:flags=lanczos,unsharp=5:5:0.7,eq=contrast=1.04:saturation=1.08,fps=30[vo];"
    fc+="[aa]highpass=f=80,afftdn=nr=8:nf=-38,aresample=48000[ao]"
    subprocess.run(['ffmpeg','-v','error','-y','-i',SRC,'-filter_complex',fc,'-map','[vo]','-map','[ao]','-c:v','libx264','-crf','12','-preset','veryfast','-pix_fmt','yuv420p','-c:a','pcm_s16le','-ac','2',f'pezzo_{n}.mkv'],check=True)
    print(n,'ok')
