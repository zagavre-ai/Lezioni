import cv2,numpy as np,sys,os
sys.path.insert(0,'/home/user/w/vec')
from vec2 import load,snap
def detect(bgr,min_area=2200):
    H,W=bgr.shape[:2]
    g=cv2.cvtColor(bgr,cv2.COLOR_BGR2GRAY)
    nonwhite=(bgr.min(axis=2)<238).astype(np.float32)
    dens=cv2.boxFilter(nonwhite,-1,(11,11))
    e=(cv2.Canny(g,30,90)>0).astype(np.float32); ed=cv2.boxFilter(e,-1,(11,11))
    m=((dens>0.80)&(ed>0.04)).astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_RECT,(45,45)))
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((11,11),np.uint8))
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); R=[]
    for c in cs:
        x,y,w,h=cv2.boundingRect(c)
        if w*h<min_area or w<30 or h<30: continue
        if w>0.9*W and h>0.9*H: continue
        R.append(snap(bgr,(x,y,w,h),pad=4))
    return R
if __name__=='__main__':
    import glob,json
    out={}
    for n in sys.argv[1:]:
        bgr=load(n); R=detect(bgr); out[n]=R; print(n,R)
        o=bgr.copy()
        for x,y,w,h in R: cv2.rectangle(o,(x,y),(x+w,y+h),(0,0,255),2)
        cv2.imwrite('/tmp/ap_'+n.split('.')[0]+'.png',o)
    json.dump(out,open('/home/user/w/vec/photos_auto.json','w'))
