import cv2,numpy as np,sys
nm=sys.argv[1]
o=cv2.imread('/home/user/w/pptx/ppt/media/image17.jpeg');r=cv2.imread('full.png')
def mk(im):
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY);bl=cv2.GaussianBlur(g,(0,0),8);d=bl.astype(int)-g.astype(int);return (d>int(sys.argv[2]) if len(sys.argv)>2 else d>25)
a=mk(o);b=mk(r)
da=cv2.distanceTransform((~b).astype(np.uint8),cv2.DIST_L2,5)
miss=(a&(da>1.5)).astype(np.uint8)
miss=cv2.dilate(miss,np.ones((3,3),np.uint8))&a.astype(np.uint8)   # stay in orig ink
np.save(nm+'.npy',miss);print(nm,miss.sum())
