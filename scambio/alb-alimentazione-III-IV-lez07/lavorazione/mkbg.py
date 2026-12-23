import numpy as np, subprocess, math
w,h=480,270; N=360
yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
base=np.array([11,21,48],np.float32)
blobs=[(0.30,0.35,1,2,0,1.5,(32,96,175),0.55,140),(0.75,0.6,2,1,1.0,0.3,(40,80,160),0.45,170),(0.5,0.8,1,3,2.0,2.2,(20,70,150),0.40,120),(0.85,0.2,3,1,0.5,1.0,(60,110,190),0.30,100)]
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r','30','-i','-','-vf','scale=1920:1080:flags=bicubic','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','/tmp/w/bg_blue.mp4'],stdin=subprocess.PIPE)
for f in range(N):
    ph=2*math.pi*f/N
    img=np.tile(base,(h,w,1))
    for cx,cy,fx,fy,px,py,col,al,r in blobs:
        x=(cx+0.12*math.sin(fx*ph+px))*w; y=(cy+0.12*math.cos(fy*ph+py))*h
        d=np.exp(-(((xx-x)**2+(yy-y)**2)/(2*(r*0.55)**2)))
        for c in range(3): img[...,c]+= (col[c]-base[c])*al*d
    ff.stdin.write(np.clip(img,0,255).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait()
