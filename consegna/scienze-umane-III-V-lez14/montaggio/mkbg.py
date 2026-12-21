import numpy as np, subprocess, math
from PIL import Image
w,h=480,270; N=240
yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','bg_blue.mp4'],stdin=subprocess.PIPE)
for i in range(N):
    t=2*math.pi*i/N
    base=np.zeros((h,w,3),np.float32); base[:]=(11,21,48)
    g=(xx/w*0.5+yy/h*0.5)[...,None]; base+=g*np.array([6,22,48],np.float32)
    for k,(cx,cy,r,amp,col) in enumerate([(0.2,0.3,0.45,0.9,(32,96,175)),(0.8,0.7,0.5,0.8,(32,96,175)),(0.55,0.2,0.3,0.5,(70,120,200))]):
        x0=(cx+0.08*math.cos(t*(k+1)+k))*w; y0=(cy+0.1*math.sin(t*(k+1)+2*k))*h
        d=np.sqrt(((xx-x0)/w)**2+((yy-y0)/w)**2)
        a=np.clip(1-d/r,0,1)**2*0.28*amp
        base+=a[...,None]*(np.array(col,np.float32)-base)
    im=Image.fromarray(np.clip(base,0,255).astype(np.uint8)).resize((1920,1080),Image.BICUBIC)
    p.stdin.write(im.tobytes())
p.stdin.close(); p.wait()
