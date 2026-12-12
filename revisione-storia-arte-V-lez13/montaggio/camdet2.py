import cv2,numpy as np,json
cap=cv2.VideoCapture('mat/video.mp4')
def fr(n):
    cap.set(cv2.CAP_PROP_POS_FRAMES,n);ok,f=cap.read();return f
f0=fr(150);f1=fr(2100*30)
# posizione approssimata della webcam nel fotogramma 2100 s: cerco il riquadro dell'immagine bianca
T=[f0[336+10:336+120,820+5:820+50].astype(np.float32)]
# template dal 2100: cerca vicino a (818,30)
reg=f1[0:200,780:1092]
m=cv2.matchTemplate(reg.astype(np.float32),T[0],cv2.TM_CCOEFF_NORMED);_,mv,_,ml=cv2.minMaxLoc(m)
print('match in 2100',mv,ml)
x1,y1=ml[0]+780-5,ml[1]-10
T.append(f1[y1+10+0:y1+120,x1+5:x1+50].astype(np.float32));print('cam2100 pos',x1,y1)
res=[];cap.set(cv2.CAP_PROP_POS_FRAMES,0);n=0
while True:
    ok=cap.grab()
    if not ok:break
    if n%30==0:
        ok,f=cap.retrieve()
        best=(0,0,0)
        for t in T:
            m=cv2.matchTemplate(f[0:614,700:1092].astype(np.float32),t,cv2.TM_CCOEFF_NORMED);_,mv,_,ml=cv2.minMaxLoc(m)
            if mv>best[0]:best=(mv,ml[0]+700-5,ml[1]-10)
        res.append((n//30,best[1],best[2],round(float(best[0]),3)))
    n+=1
json.dump(res,open('lav/cam2.json','w'))
from collections import Counter
print(len(res),Counter((r[1]//8*8,r[2]//8*8) for r in res).most_common(12),min(r[3] for r in res))
