import cv2,numpy as np,sys
from scipy.ndimage import distance_transform_edt as edt
from scipy import ndimage as ndi
o=cv2.imread('/home/user/w/pptx/ppt/media/image18.jpeg');r=cv2.imread('/home/user/w/vec/image18_render.png')
def mk(im,mode):
  if mode=='nw': return im.astype(int).sum(2)<615
  g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY);hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
  return (g<110)|((hsv[...,1]>70)&(hsv[...,2]>60))
regs={'A':(0,1300,0,900),'B':(1300,2560,0,900),'C':(2560,3880,0,900),'text':(0,3880,900,1088)}
def run(mode,show=False):
  O=mk(o,mode);R=mk(r,mode)
  for k,(x0,x1,y0,y1) in regs.items():
    a=O[y0:y1,x0:x1];b=R[y0:y1,x0:x1]
    da=edt(~b);db=edt(~a)
    f=lambda m,d,t:100*(d[m]<=t).mean()
    print(mode,k,'o->r 1.5/2: %.1f %.1f  r->o 1.5/2: %.1f %.1f'%(f(a,da,1.5),f(a,da,2),f(b,db,1.5),f(b,db,2)))
  if show:
    for nm,(a,b) in {'o->r':(O,R),'r->o':(R,O)}.items():
      miss=a&(edt(~b)>2);miss[900:]=False
      lab,n=ndi.label(ndi.binary_dilation(miss,iterations=6));out=[]
      for i,s in enumerate(ndi.find_objects(lab)):
        out.append(((miss[s]&(lab[s]==i+1)).sum(),s[1].start,s[1].stop,s[0].start,s[0].stop))
      out.sort(reverse=True);print(nm,miss.sum());[print(c) for c in out[:int(sys.argv[2]) if len(sys.argv)>2 else 15]]
run('nw');run('union',len(sys.argv)>1)
