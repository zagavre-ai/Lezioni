import sys, json, subprocess, os
sys.path.insert(0,'/home/work/lib')
from topics import T
from align import segmenti_tema
GAIN={1:2.0,2:2.8}
def compose(n, piano_file):
    P=json.load(open(piano_file))[str(n)]; t=T[n]
    segs,dur=segmenti_tema(t)   # per ottenere i pezzi puliti
    from align import topic_words
    _,off,pz=topic_words(t)
    st=P['stati']; lst=f'/home/work/seg/t{n}.ffconcat'
    with open(lst,'w') as f:
        for i,(a,fn) in enumerate(st):
            b=st[i+1][0] if i+1<len(st) else off
            a0=0.0 if i==0 else a
            f.write(f"file '{fn}'\nduration {max(0.04,b-a0):.3f}\n")
        f.write(f"file '{st[-1][1]}'\n")
    bgf=f'/home/work/seg/bg{n}.mp4'
    os.makedirs(f'/home/work/seg/p{n}',exist_ok=True); lp=open(f'/home/work/seg/p{n}/list.txt','w')
    for i,(a,fn) in enumerate(st):
        b=st[i+1][0] if i+1<len(st) else off
        a0=0.0 if i==0 else a; d=max(0.04,b-a0); nf=max(1,round(d*30))
        pc=f'/home/work/seg/p{n}/{i:03d}.mp4'
        subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-framerate','30','-i',fn,'-frames:v',str(nf),'-vf','format=yuv420p','-c:v','libx264','-preset','veryfast','-tune','stillimage','-crf','10','-g','30','-threads','2',pc],check=True)
        lp.write(f"file '{pc}'\n")
    lp.close()
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'/home/work/seg/p{n}/list.txt','-c','copy',bgf],check=True)
    ins=['-i',bgf,'-loop','1','-framerate','30','-t',f'{off:.3f}','-i','/home/work/img/maschera.png']
    fc=[]; vs=[]; as_=[]
    for k,(vid,ca,cb,o) in enumerate(pz):
        ins+=['-ss',f'{ca:.3f}','-t',f'{cb-ca:.3f}','-i',f'/home/work/master/tondo{vid}.mkv']
        vs.append(f'[{k+2}:v]'); as_.append(f'[{k+2}:a]')
    if len(pz)>1:
        fc.append(''.join(a for pair in zip(vs,as_) for a in pair)+f'concat=n={len(pz)}:v=1:a=1[pv][pa]')
        pvl,pal='[pv]','[pa]'
    else: pvl,pal=vs[0],as_[0]
    fc.append(f'[1:v]format=gray[m];{pvl}format=rgba[pr];[pr][m]alphamerge[pt]')
    fc.append(f'[0:v]format=yuv420p[bg];[bg][pt]overlay=1516:150:shortest=0:format=auto,format=yuv420p[v]')
    fc.append(f'{pal}volume={GAIN[pz[0][0]]}dB,alimiter=limit=0.89,aresample=48000[a]')
    out=f'/home/work/seg/t{n}.mp4'
    cmd=['ffmpeg','-v','error','-y']+ins+['-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-t',f'{off:.3f}',
         '-c:v','libx264','-preset','veryfast','-crf','14','-r','30','-c:a','aac','-b:a','192k','-ar','48000',out]
    subprocess.run(cmd,check=True); return out,off
if __name__=='__main__':
    n=int(sys.argv[1]); print(compose(n,sys.argv[2]))
