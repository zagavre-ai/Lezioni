import cv2,numpy as np,json
cap=cv2.VideoCapture('/tmp/w/mat/LEZIONE 5 OLTRE L_IMPRESSIONISMO.mp4')
res=[];n=0
k=np.ones((5,5),np.uint8)
while True:
    if not cap.grab():break
    if n%30==15:
        ok,f=cap.retrieve()
        m=(f.min(axis=2)<246).astype(np.uint8)
        m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,k)
        c,lab,st,_=cv2.connectedComponentsWithStats(m,connectivity=4)
        best=None
        for i in range(1,c):
            x,y,w,h,a=st[i]
            if 238<=w<=256 and 130<=h<=146 and a>0.8*w*h:
                best=(int(x),int(y),int(w),int(h));break
        res.append([n//30]+(list(best) if best else [None]*4))
    n+=1
json.dump(res,open('/tmp/w/lav/scan3.json','w'))
print(len(res),sum(1 for r in res if r[1] is None))
