import cv2,numpy as np,sys
from scipy.ndimage import distance_transform_edt as edt
o=cv2.imread('/home/user/w/pptx/ppt/media/image18.jpeg');r=cv2.imread('/home/user/w/vec/image18_render.png')
def ink(im,t=110): return cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)<t
def inkc(im): # colored (red/violet/gold) ink too: saturation
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); return (hsv[...,1]>70)&(hsv[...,2]>60)
O=ink(o);R=ink(r)
regs={'A':(0,1300,0,900),'B':(1300,2560,0,900),'C':(2560,3880,0,900),'text':(0,3880,900,1088)}
def rep(O,R,tag):
  for k,(x0,x1,y0,y1) in regs.items():
    a=O[y0:y1,x0:x1];b=R[y0:y1,x0:x1]
    da=edt(~b);db=edt(~a)
    f=lambda m,d,t:100*(d[m]<=t).mean()
    print(tag,k,'o->r 1.5/2: %.1f %.1f  r->o 1.5/2: %.1f %.1f'%(f(a,da,1.5),f(a,da,2),f(b,db,1.5),f(b,db,2)))
rep(O,R,'dark')
rep(inkc(o),inkc(r),'color')
if len(sys.argv)>1:
  from scipy import ndimage as ndi
  for nm,(a,b) in {'dark':(O,R),'col':(inkc(o),inkc(r))}.items():
    miss=a&(edt(~b)>2)
    lab,n=ndi.label(ndi.binary_dilation(miss,iterations=6))
    objs=ndi.find_objects(lab)
    out=[]
    for i,s in enumerate(objs):
      c=(miss[s]&(lab[s]==i+1)).sum()
      out.append((c,s[1].start,s[1].stop,s[0].start,s[0].stop))
    out.sort(reverse=True)
    print(nm,'miss px',miss.sum())
    for c in out[:25]: print(c)
