import json,subprocess,sys
P=json.load(open('pezzi.json'))
O='/work/lez/orig.mp4'
import os; os.makedirs('/work/build/pz',exist_ok=True)
for nome,v in P.items():
    keep=v['keep']; n=len(keep); fv=[];fa=[]
    for i,(s,e) in enumerate(keep):
        d=e-s
        fv.append(f"[0:v]trim=start={s}:end={e},setpts=PTS-STARTPTS,fps=30,crop=58:58:781:408,hqdn3d=1.5:1.5:3:3,scale=280:280:flags=lanczos,unsharp=5:5:0.7:5:5:0.0,eq=contrast=1.06:saturation=1.08:brightness=0.01[v{i}]")
        fa.append(f"[0:a]atrim=start={s}:end={e},asetpts=PTS-STARTPTS,afade=t=in:d=0.025,afade=t=out:st={d-0.025:.3f}:d=0.025[a{i}]")
    fc=';'.join(fv+fa)+';'+''.join(f'[v{i}]' for i in range(n))+f'concat=n={n}:v=1:a=0[V];'+''.join(f'[a{i}]' for i in range(n))+f'concat=n={n}:v=0:a=1,highpass=f=80,afftdn=nr=6:nf=-45[A]'
    out=f'pz/{nome}'
    subprocess.run(['ffmpeg','-v','error','-y','-i',O,'-filter_complex',fc,'-map','[V]','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p','-r','30',out+'_c.mp4','-map','[A]','-ar','48000','-ac','1','-c:a','pcm_s16le',out+'.wav'],check=True)
    d=lambda f: float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
    print(nome,round(v['dur'],2),round(d(out+'_c.mp4'),2),round(d(out+'.wav'),2),flush=True)
