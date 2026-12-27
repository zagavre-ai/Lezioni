import cv2,sys,numpy as np
sys.path.insert(0,'/home/user/w/vec')
from vec2 import load
def pair(n,w=900,crop=None):
    o=load(n); r=cv2.imread('/home/user/w/vec/svg/'+n.split('.')[0]+'_r.png'); r=cv2.resize(r,(o.shape[1],o.shape[0]),interpolation=cv2.INTER_AREA)
    if crop: x,y,cw,ch=crop; o=o[y:y+ch,x:x+cw]; r=r[y:y+ch,x:x+cw]
    s=w/(o.shape[1]*2); o=cv2.resize(o,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); r=cv2.resize(r,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
    return np.hstack([o,np.full((o.shape[0],6,3),(0,0,255),np.uint8),r])
if __name__=='__main__':
    n=sys.argv[1]; crop=tuple(map(int,sys.argv[3:7])) if len(sys.argv)>6 else None
    cv2.imwrite(sys.argv[2],pair(n,int(os.environ.get('MW',1800)) if False else 1800,crop))
