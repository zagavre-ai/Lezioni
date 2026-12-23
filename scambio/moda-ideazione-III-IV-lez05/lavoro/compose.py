import subprocess,sys,os
W='/home/user/w'
for n in map(int,sys.argv[1:]):
    o=f'{W}/out/slide_A{n}.mp4'
    if os.path.exists(o+'.ok'):continue
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{W}/out/list_A{n}.txt','-i',f'{W}/out/prof_A{n}.mp4','-loop','1','-i',f'{W}/out/mask.png',
     '-filter_complex','[0:v]fps=30,format=yuv420p[bg];[1:v]scale=270:270:flags=lanczos,format=yuva420p[t];[2:v]format=gray[m];[t][m]alphamerge[tt];[bg][tt]overlay=1505:155:eof_action=endall:shortest=1[v]',
     '-map','[v]','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','copy','-shortest',o],check=True)
    open(o+'.ok','w').close();print('ok',n,flush=True)
