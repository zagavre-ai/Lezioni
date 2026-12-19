import numpy as np,subprocess,math
W,H=1920,1080;N=360
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
base=np.zeros((H,W,3),np.float32)
c0=np.array([11,21,48],np.float32);c1=np.array([22,52,110],np.float32)
g=(xx/W*0.6+yy/H*0.4)[...,None];base=c0*(1-g)+c1*g
def blob(cx,cy,r,col,a):
    d=((xx-cx)**2+(yy-cy)**2)/(r*r);return (np.exp(-d)*a)[...,None]*np.array(col,np.float32)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p','bg_blu.mp4'],stdin=subprocess.PIPE)
# sottoriquadro a metà risoluzione per velocità
for i in range(N):
    t=i/N*2*math.pi
    f=base.copy()
    f+=blob(500+260*math.cos(t),300+120*math.sin(t),520,(40,110,210),0.30)
    f+=blob(1500+200*math.sin(t),800+140*math.cos(t),600,(255,230,0),0.07)
    f+=blob(1000+300*math.sin(t+2),540+200*math.cos(t+1),480,(60,140,230),0.20)
    p.stdin.write(np.clip(f,0,255).astype(np.uint8).tobytes())
p.stdin.close();p.wait();print('ok')
