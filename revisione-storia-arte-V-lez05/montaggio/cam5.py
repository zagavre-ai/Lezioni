import cv2,numpy as np,json,subprocess
from collections import Counter
SRC='/tmp/w/mat/LEZIONE 5 OLTRE L_IMPRESSIONISMO.mp4'
sc=json.load(open('/tmp/w/lav/cam_scan.json'))
pos=[(a[1],a[2]) for a in sc]
W,H=245,137;OW,OH=412,310;cw=183
cap=cv2.VideoCapture(SRC)
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','10','-pix_fmt','yuv420p','/tmp/w/build/cam.mp4'],stdin=subprocess.PIPE)
n=0
while True:
    ok,f=cap.read()
    if not ok:break
    s=min(n//30,len(pos)-1);x,y=pos[s]
    x+=1;y+=1
    c=f[y:y+H,x+(W-cw)//2+4:x+(W-cw)//2+4+cw]
    c=cv2.resize(c,(OW,OH),interpolation=cv2.INTER_LANCZOS4)
    bl=cv2.GaussianBlur(c,(0,0),1.2);c=cv2.addWeighted(c,1.35,bl,-0.35,0)
    ff.stdin.write(c.tobytes());n+=1
ff.stdin.close();ff.wait();print('fotogrammi',n)
