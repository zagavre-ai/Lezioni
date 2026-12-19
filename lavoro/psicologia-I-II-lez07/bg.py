import numpy as np,subprocess
w,h=480,270;N=300
yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
base=np.array([6,13,34],np.float32)
blobs=[(0.25,0.35,150,(20,70,150),0.0,1),(0.75,0.6,180,(30,110,190),1.7,-1),(0.55,0.15,110,(12,45,110),3.1,1),(0.9,0.9,120,(120,70,40),4.4,-1),(0.1,0.85,130,(25,80,160),5.5,1)]
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r','30','-i','-','-vf','scale=1920:1080:flags=bicubic','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','/tmp/w/g/bg.mp4'],stdin=subprocess.PIPE)
for k in range(N):
    a=2*np.pi*k/N;img=np.tile(base,(h,w,1))
    for cx,cy,r,col,ph,d in blobs:
        x0=(cx+0.08*np.sin(a*d+ph))*w;y0=(cy+0.10*np.cos(a*d*1+ph))*h
        g=np.exp(-((xx-x0)**2+(yy-y0)**2)/(2*r*r))[...,None]
        img+=g*np.array(col,np.float32)*0.32
    p.stdin.write(np.clip(img,0,255).astype(np.uint8).tobytes())
p.stdin.close();p.wait();print('bg ok')
