import sys,os,json,subprocess
sys.path.insert(0,'/home/user/lav/tools')
import blocks
from PIL import Image,ImageDraw
SRC='/home/user/lav/mat/video13.mp4'; SL='/home/user/lav/build/slides'
sil=[tuple(map(float,l.split())) for l in open('/home/user/lav/sil.txt')]
def pieces(a,b):
    cuts=[(s,e) for s,e in sil if e-s>2.5 and a<s and e<b]
    P=[];cur=a
    for s,e in cuts: P.append((cur,s+0.5)); cur=e-0.5
    P.append((cur,b)); return P
def mapper(P):
    def f(t):
        o=0
        for x,y in P:
            if t<x: return o
            if t<=y: return o+t-x
            o+=y-x
        return o
    return f
def build(name,blk,out):
    P=pieces(blk['a'],blk['b']); f=mapper(P); D=sum(y-x for x,y in P)
    ev=blk.get('ev')
    lst=[]
    if ev:
        for i,(t,s,c) in enumerate(ev):
            t0=f(t); t1=f(ev[i+1][0]) if i+1<len(ev) else D
            if t1-t0>0.01: lst.append((f"{SL}/{s}_{c}.png",t1-t0))
    else: lst=[(blk['bgpng'],D)]
    segs=[]
    for k,(p,d) in enumerate(lst):
        sg=f"{out}_s{k}.mkv"; segs.append(sg)
        subprocess.run(['ffmpeg','-y','-v','error','-loop','1','-framerate','30','-t',f"{d:.4f}",'-i',p,'-c:v','libx264','-preset','veryfast','-tune','stillimage','-crf','12','-pix_fmt','yuv420p','-r','30',sg],check=True)
    open(out+'.txt','w').write(''.join(f"file '{g}'\n" for g in segs))
    base=out
    cl=[]
    for i,(x,y) in enumerate(P):
        c=f"{base}_c{i}.mkv"; cl.append(c)
        subprocess.run(['ffmpeg','-y','-v','error','-ss',f"{x:.3f}",'-t',f"{y-x:.3f}",'-i',SRC,'-vf','crop=180:135:854:341,scale=412:309:flags=lanczos,unsharp=5:5:0.7,fps=30','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv444p','-c:a','pcm_s16le','-ar','48000',c],check=True)
    open(base+'_c.txt','w').write(''.join(f"file '{c}'\n" for c in cl))
    fc="[0:v][2:v]alphamerge[cam];[1:v]format=yuv420p[bg];[bg][cam]overlay=1428:148:format=auto,format=yuv420p[vo];"
    fc+="[0:a]highpass=f=80,afftdn=nr=6:nf=-45,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[ao]"
    cmd=['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',base+'_c.txt','-f','concat','-safe','0','-i',out+'.txt','-i','/home/user/lav/build/mask.mkv','-filter_complex',fc,'-map','[vo]','-map','[ao]','-t',f"{D:.3f}",
         '-c:v','libx264','-preset','veryfast','-crf','17','-r','30','-c:a','aac','-b:a','192k','-ar','48000',out+'.mp4']
    subprocess.run(cmd,check=True); print(name,'durata',round(D,2),'pezzi',P)
    json.dump({'P':P,'D':D,'ev':[(f(t),s,c) for t,s,c in (ev or [])]},open(out+'.json','w'))
if __name__=='__main__':
    m=Image.new('L',(412,309),0); ImageDraw.Draw(m).rounded_rectangle((0,0,411,308),16,fill=255); m.save('/home/user/lav/build/mask.png')
    os.makedirs('/home/user/lav/build/doc',exist_ok=True)
    for k in sys.argv[1:]:
        blk=getattr(blocks,k)
        if k=='INTRO': blk=dict(blk,bgpng='/home/user/lav/build/cover_box.png')
        build(k,blk,f'/home/user/lav/build/doc/{k}')
