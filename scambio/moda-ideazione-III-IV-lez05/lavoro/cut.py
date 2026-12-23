import json,subprocess,sys
TOP=json.load(open('/home/user/w/pr/edl.json'))
for t in TOP:
    n=t['n'];o=f'/home/user/w/out/prof_A{n}.mp4'
    import os
    if os.path.exists(o+'.ok'):continue
    iv=t['iv'];k=len(iv)
    f=['[0:v]crop=66:66:777:404,fps=30,scale=280:280:flags=lanczos,unsharp=5:5:0.6,eq=contrast=1.04:saturation=1.05[v0]',
       '[0:a]aresample=48000[a0]']
    f.append(f'[v0]split={k}'+''.join(f'[vv{i}]' for i in range(k)))
    f.append(f'[a0]asplit={k}'+''.join(f'[aa{i}]' for i in range(k)))
    for i,(a,b) in enumerate(iv):
        f.append(f'[vv{i}]trim=start={a:.3f}:end={b:.3f},setpts=PTS-STARTPTS[v{i+1}]')
        f.append(f'[aa{i}]atrim=start={a:.3f}:end={b:.3f},asetpts=PTS-STARTPTS[a{i+1}]')
    f.append(''.join(f'[v{i+1}][a{i+1}]' for i in range(k))+f'concat=n={k}:v=1:a=1[vo][ao0]')
    f.append('[ao0]highpass=f=80,afftdn=nr=6:nf=-45,aresample=48000[ao]')
    open(f'/home/user/w/out/f{n}.txt','w').write(';\n'.join(f))
    subprocess.run(['ffmpeg','-v','error','-y','-i','/home/user/w/mat/lez.mp4','-filter_complex_script',f'/home/user/w/out/f{n}.txt','-map','[vo]','-map','[ao]','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k',o],check=True)
    open(o+'.ok','w').close();print('ok',n,flush=True)
