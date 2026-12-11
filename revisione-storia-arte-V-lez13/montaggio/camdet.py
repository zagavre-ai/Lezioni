import cv2,numpy as np,json,subprocess
src='mat/video.mp4'
cap=cv2.VideoCapture(src);fps=30
cap.set(cv2.CAP_PROP_POS_FRAMES,150);ok,f=cap.read()
# template: colonna sinistra della webcam (scaffale)
tx,ty=820,336
T=f[ty+10:ty+120,tx+5:tx+50].astype(np.float32)
res=[];n=0;cap.set(cv2.CAP_PROP_POS_FRAMES,0)
while True:
    ok,f=cap.read()
    if not ok:break
    if n%30==0:
        reg=f[250:520,700:1092]
        m=cv2.matchTemplate(reg.astype(np.float32),T,cv2.TM_CCOEFF_NORMED)
        _,mv,_,ml=cv2.minMaxLoc(m)
        res.append((n//30,ml[0]+700-5,ml[1]+250-10,round(float(mv),3)))
    else:
        cap.grab()
    n+=1
json.dump(res,open('lav/cam.json','w'))
from collections import Counter
print(Counter((r[1],r[2]) for r in res).most_common(8));print('min score',min(r[3] for r in res))
