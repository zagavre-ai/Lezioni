import subprocess,sys
n=sys.argv[1]
subprocess.run(['ffmpeg','-v','error','-y','-i',f'pz/{n}_s.mp4','-i',f'pz/{n}_c.mp4','-loop','1','-i','mask280.png','-i',f'pz/{n}.wav',
 '-filter_complex','[1:v]format=rgba[c];[2:v]format=gray[m];[c][m]alphamerge=shortest=1[cm];[0:v][cm]overlay=1510:120:shortest=1,format=yuv420p[V];[3:a]aresample=48000,pan=stereo|c0=c0|c1=c0[A]',
 '-map','[V]','-map','[A]','-c:v','libx264','-crf','17','-preset','veryfast','-c:a','aac','-b:a','192k','-ar','48000','-shortest',f'pz/{n}_blk.mp4'],check=True)
