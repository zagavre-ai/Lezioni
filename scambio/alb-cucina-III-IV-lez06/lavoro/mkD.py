import subprocess,sys,json,os
E=json.load(open('edl.json'))
for k in sys.argv[1:]:
    W='../w/'
    cmd=['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'png/{k}.txt','-i',f'{W}{k}_tondo.mp4','-loop','1','-i','mask290.png','-i',f'{W}{k}_prof.wav',
     '-filter_complex','[0:v]fps=30,format=yuv420p[bg];[1:v]format=yuv420p[t];[2:v]format=gray[m];[t][m]alphamerge[tm];[bg][tm]overlay=1530:110:shortest=0,format=yuv420p[v]',
     '-map','[v]','-map','3:a','-t',str(E[k]['dur']),'-c:v','libx264','-preset','veryfast','-crf','19','-r','30','-c:a','aac','-b:a','192k','-ar','48000',f'../w/D_{k}.mp4']
    subprocess.run(cmd,check=True);print(k,'ok',flush=True)
