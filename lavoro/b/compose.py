import sys,json,subprocess; sys.path.insert(0,'/tmp/claude-0/s/185325064225/scratchpad/w/b')
from lib import *
def compose_piece(k,fin=0.3,fout=0.3,out=None):
    clips=json.load(open(f'{W}/clips_{k}.json'))
    lst=''.join(f"file '{c[0]}'\n" for c in clips)
    open(f'{W}/bg_{k}.txt','w').write(lst)
    out=out or f'{W}/D{k}.mp4'
    d=dur(f'{W}/P{k}.mkv')
    fc=(f"[1:v]format=yuva420p[t0];[2:v]format=gray[m];[t0][m]alphamerge[t];"
        f"[0:v][t]overlay=x=1608:y=108:shortest=0,fade=t=in:st=0:d={fin}:color=white,fade=t=out:st={d-fout:.3f}:d={fout}:color=white,format=yuv420p[V]")
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{W}/bg_{k}.txt','-i',f'{W}/P{k}.mkv','-loop','1','-i',W+'/mask.png','-filter_complex',fc,'-map','[V]','-map','1:a','-t',f'{d:.3f}','-c:v','libx264','-preset','veryfast','-crf','19','-r','30','-c:a','aac','-b:a','192k','-ar','48000','-ac','2',out],check=True)
    return out
if __name__=='__main__': print(compose_piece(int(sys.argv[1])), dur(f'{W}/D{sys.argv[1]}.mp4'))
