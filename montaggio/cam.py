# Ritaglio 4:3 della webcam del docente dall'originale, per ogni fotogramma, ingrandito (Lanczos + nitidezza leggera)
import cv2,numpy as np,subprocess
SRC='/tmp/claude-0/s/935009257754/scratchpad/w/mat/LEZIONE 11 ARCHITETTURA MODERNA.mp4'
X,Y,W,H=816,324,246,138   # webcam nell'originale (misurata)
OW,OH=412,310
cw=int(round(H*4/3))
cap=cv2.VideoCapture(SRC)
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','10','-pix_fmt','yuv420p','/tmp/claude-0/s/935009257754/scratchpad/w/build/cam.mp4'],stdin=subprocess.PIPE)
n=0
while True:
    ok,f=cap.read()
    if not ok:break
    cam=f[Y:Y+H,X:X+W]
    x0=(W-cw)//2+4
    c=cv2.resize(cam[:,x0:x0+cw],(OW,OH),interpolation=cv2.INTER_LANCZOS4)
    bl=cv2.GaussianBlur(c,(0,0),1.2);c=cv2.addWeighted(c,1.35,bl,-0.35,0)
    ff.stdin.write(c.tobytes());n+=1
ff.stdin.close();ff.wait();print('fotogrammi',n)
