import sys,cv2,numpy as np
sys.path.insert(0,'.')
from tr import *
def comps(path,box,kind,dil=(5,3),minpx=4):
    im=load(path); M=masks(im); x0,y0,x1,y1=box
    r=im[y0:y1,x0:x1].astype(int); lum=r.mean(2); sat=r.max(2)-r.min(2)
    b,g,rr=r[...,0],r[...,1],r[...,2]
    if kind=='cyan':
        bl=(M['blue']).astype(np.uint8); n0,l0,s0,_=cv2.connectedComponentsWithStats(bl,connectivity=8)
        big=np.zeros(bl.shape,bool)
        for i in range(1,n0):
            if s0[i][4]>400: big|=(l0==i)
        m=(M['blue']&~big)[y0:y1,x0:x1]
    elif kind=='dark': m=(lum<170)&(sat<70)
    elif kind=='light': m=(lum>232)
    elif kind=='red': m=M['red'][y0:y1,x0:x1]
    m=(m.astype(np.uint8))*255
    d=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_RECT,dil))
    n,lab,st,_=cv2.connectedComponentsWithStats(d)
    out=[]
    for i in range(1,n):
        x,y,w,h,a=st[i]
        sub=m[y:y+h,x:x+w][lab[y:y+h,x:x+w]==i]
        if (sub>0).sum()<minpx: continue
        out.append((x+x0,y+y0,x+x0+w,y+y0+h,int((sub>0).sum())))
    return sorted(out,key=lambda t:(t[1]//6,t[0]))
if __name__=='__main__':
    p=sys.argv[1]; box=tuple(map(int,sys.argv[2:6])); kind=sys.argv[6]
    for c in comps(p,box,kind): print(c)
