import subprocess,sys
from lib import *
def comp(k,out):
    d=dur(f'{B}clip/slides{k}.mp4')
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{B}clip/slides{k}.mp4','-i',f'{B}clip/tondo{k}.mp4','-loop','1','-i',B+'mask.png','-loop','1','-i',B+'ring.png',
     '-filter_complex','[1:v][2:v]alphamerge[t];[0:v][t]overlay=1526:150[a];[a][3:v]overlay=1526:150:shortest=1,format=yuv420p[o]','-map','[o]','-t',f'{d:.3f}','-r','30','-c:v','libx264','-preset','veryfast','-crf','17',out],check=True)
if __name__=='__main__': comp(int(sys.argv[1]),sys.argv[2])
