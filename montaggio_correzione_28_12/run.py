import sys;sys.path.insert(0,'/tmp/claude-0/s/866124697466/work/c5p')
from patch import *
OUT='/tmp/claude-0/s/866124697466/work/c5p/mid.mp4'
ch=Chrome()
OLD={('COP','a'):old_crop(471,'COP'),('COP','b'):old_crop(876,'COP'),('D0','a'):old_crop(1500,'D0'),
     ('ARGS','a'):old_crop(2398+45,'ARGS'),('ARGS','b'):old_crop(2894,'ARGS')}
dec=subprocess.Popen(['nice','-n','10','ffmpeg','-v','error','-threads','2','-ss',str(K1/30),'-i',V,'-frames:v',str(K2-K1),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['nice','-n','10','ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv444p','-threads','2','-an',OUT],stdin=subprocess.PIPE)
FS=W*H*3
for f in range(K1,K2):
    buf=dec.stdout.read(FS)
    if len(buf)<FS: print('short',f);break
    fr_=np.frombuffer(buf,np.uint8).reshape(H,W,3)
    act=[a for a in scene_of(f) if a[0] in GEO]
    if act:
        fr_=fr_.astype(np.float32)
        body = len(scene_of(f))==1
        for n,w,t in act:
            al,sc=alpha_scale(n,t)
            x0,y0,x1,y1=GEO[n]['clip']
            Rn=ch.R(n,sc)
            if body:
                fr_[y0:y1,x0:x1]=255+al*(Rn-255)
            else:
                key=(n,'a' if (t<2 or n=='D0') else 'b')
                Ro=OLD[key]
                fr_[y0:y1,x0:x1]+=w*al*(Rn-Ro)
        fr_=np.clip(fr_+0.5,0,255).astype(np.uint8)
    enc.stdin.write(fr_.tobytes())
    if f%200==0: print(f,flush=True)
enc.stdin.close();enc.wait();print('done')
