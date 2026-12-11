import numpy as np, subprocess, math
w,h=480,270
yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
base=np.array([11,21,48],np.float32)
blu=np.array([32,96,175],np.float32); az=np.array([60,130,220],np.float32)
N=300
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','/tmp/w/bg.mp4'],stdin=subprocess.PIPE)
from PIL import Image
for f in range(N):
    a=2*math.pi*f/N
    img=np.tile(base,(h,w,1))
    for (cx,cy,r,col,k,ph,amp) in [(0.78,0.12,0.55,blu,0.55,0.0,0.06),(0.12,0.88,0.5,blu,0.45,2.1,0.07),(0.5,0.5,0.35,az,0.16,4.2,0.1)]:
        x0=(cx+amp*math.cos(a+ph))*w; y0=(cy+amp*math.sin(a+ph))*h
        d=np.sqrt(((xx-x0)/w)**2+((yy-y0)/h*1.0)**2)
        m=np.clip(1-d/r,0,1)**2*k
        img=img*(1-m[...,None])+col*m[...,None]
    wave=(np.sin((xx/w*3+yy/h*2)*math.pi*2/1.0 - a*2)*0.5+0.5)*0.035
    img=img+ (az-base)*wave[...,None]*0.5
    im=Image.fromarray(np.clip(img,0,255).astype(np.uint8)).resize((1920,1080),Image.BICUBIC)
    p.stdin.write(im.tobytes())
p.stdin.close();p.wait();print('ok')
