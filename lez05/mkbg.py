import numpy as np, subprocess, math
W,H=960,540; T=24; fps=15; N=T*fps
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); xx/=W; yy/=H
base=np.array([11,21,48],np.float32); glow=np.array([34,86,170],np.float32)
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','%dx%d'%(W,H),'-r',str(fps),'-i','-','-vf','scale=1920:1080:flags=bicubic,fps=30','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','/tmp/claude-0/s/191182606196/scratchpad/build/bg_dark.mp4'],stdin=subprocess.PIPE)
for i in range(N):
    ph=2*math.pi*i/N
    f=np.zeros((H,W),np.float32)
    for k,(cx,cy,r,a) in enumerate(((0.25,0.3,0.55,0.55),(0.8,0.75,0.6,0.5),(0.5,0.9,0.5,0.3))):
        x0=cx+0.12*math.sin(ph+k*2.1); y0=cy+0.10*math.cos(ph*1+k*1.7)
        d=np.sqrt(((xx-x0)*1.78)**2+(yy-y0)**2)
        f+=a*np.clip(1-d/r,0,1)**1.6
    f=np.clip(f,0,1)[...,None]
    img=base+(glow-base)*f
    p.stdin.write(img.astype(np.uint8).tobytes())
p.stdin.close(); p.wait()
