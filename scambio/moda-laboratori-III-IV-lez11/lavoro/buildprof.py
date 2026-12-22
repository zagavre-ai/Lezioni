import json, subprocess, sys
SRC='/work/c/Lezione 11/Lezione 11 - Giacche.mp4'
R=json.load(open('/work/L/prof/ranges.json'))
def build(pid):
    rs=R[pid]; f=[]; cat=''
    for i,(a,b) in enumerate(rs):
        d=b-a
        f.append(f"[0:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS,crop=60:60:779:407,scale=120:120:flags=lanczos,eq=contrast=1.06:saturation=1.08:gamma=1.02,unsharp=3:3:0.5[v{i}]")
        f.append(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,highpass=f=70,afftdn=nr=6:nf=-42,afade=t=in:d=0.02,afade=t=out:st={max(0,d-0.02):.3f}:d=0.02[a{i}]")
        cat+=f"[v{i}][a{i}]"
    f.append(cat+f"concat=n={len(rs)}:v=1:a=1[v][a]")
    open(f'/work/L/prof/{pid}.fc','w').write(';\n'.join(f))
    subprocess.run(['ffmpeg','-v','error','-y','-i',SRC,'-filter_complex_script',f'/work/L/prof/{pid}.fc','-map','[v]','-map','[a]','-r','30','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-c:a','pcm_s16le','-ar','48000','-ac','1',f'/work/L/prof/{pid}.mkv'],check=True)
if __name__=='__main__':
    for p in sys.argv[1:]: build(p); print(p,'ok',flush=True)
