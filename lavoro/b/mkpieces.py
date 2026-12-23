import sys; sys.path.insert(0,'/tmp/claude-0/s/185325064225/scratchpad/w/b')
from prof import *
PIECES=[]  # per pezzo: lista (a,b) da tenere, tagli
for k in range(len(cuts)-1):
    a,b=cuts[k],cuts[k+1]
    keep=[];cur=a;removed=[]
    for (s0,s1,ok,pw) in SIL:
        if ok and s0>a+1 and s1<b-1:
            keep.append((cur,s0+0.3)); cur=s1-0.3; removed.append((s0+0.3,s1-0.3))
    keep.append((cur,b)); PIECES.append({'a':a,'b':b,'keep':keep,'removed':removed})
json.dump(PIECES,open(W+'/pieces.json','w'))
def run(k):
    P=PIECES[k]; v=[];au=[]
    for i,(x,y) in enumerate(P['keep']):
        v.append(f"[0:v]trim={x:.3f}:{y:.3f},setpts=PTS-STARTPTS,crop=58:58:781:408,scale=124:124:flags=lanczos,fps=30[v{i}]")
        au.append(f"[1:a]atrim={x:.3f}:{y:.3f},asetpts=PTS-STARTPTS[a{i}]")
    n=len(P['keep'])
    fc=';'.join(v+au)+';'+''.join(f'[v{i}]' for i in range(n))+f'concat=n={n}:v=1:a=0[V];'+''.join(f'[a{i}]' for i in range(n))+f'concat=n={n}:v=0:a=1[A]'
    out=f'{W}/P{k}.mkv'
    subprocess.run(['ffmpeg','-v','error','-y','-i',W+'/v.mp4','-i',W+'/prof48.wav','-filter_complex',fc,'-map','[V]','-map','[A]','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p','-c:a','pcm_s16le','-ar','48000',out],check=True)
    print(k,round(dur(out),2),flush=True)
if __name__=='__main__':
    for k in range(len(PIECES)): run(k)
