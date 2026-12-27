from PIL import Image, ImageFilter
import numpy as np
a=Image.open('/home/user/w/vec/image15_render.png').convert('RGB');b=Image.open('/home/user/w/pptx/ppt/media/image15.jpeg').convert('RGB')
def pair(box,n):
  w=box[2]-box[0];h=box[3]-box[1]
  im=Image.new('RGB',(w*2+10,h),'red');im.paste(b.crop(box),(0,0));im.paste(a.crop(box),(w+10,0));im.save('/home/user/w/vec/work15/'+n)
pair((820,260,1300,1150),'q2c.png');pair((960,60,1400,300),'q2h.png');pair((2380,60,3340,700),'q3a.png');pair((2450,600,3250,1180),'q3b.png')
A=np.array(a.convert('L')).astype(int);B=np.array(b.convert('L')).astype(int)
def dil(m,r):
    im=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MaxFilter(2*r+1)); return np.array(im)>0
def rep(name,box,th=110,tol=3):
    x0,y0,x1,y1=box
    ma=A[y0:y1,x0:x1]<th; mb=B[y0:y1,x0:x1]<th
    fo=1-(dil(ma,tol)&mb).sum()/max(mb.sum(),1)
    fb=1-(dil(mb,tol)&ma).sum()/max(ma.sum(),1)
    print(f'{name}: original ink px farther than {tol}px from my ink: {fo*100:.0f}% ; my ink px farther than {tol}px from original ink: {fb*100:.0f}% (n_orig={mb.sum()}, n_mine={ma.sum()})')
for t in (2,6,12):
    rep('dis2 dress',(860,280,1250,1110),tol=t);rep('dis3 dress',(2480,300,3230,1140),tol=t)
rep('dis3 cyl',(1880,240,2520,1010));rep('dis2 rect',(160,200,1310,1000),th=200);rep('dis2 arms',(580,285,1520,345),tol=3);rep('dis3 arms',(2380,280,3330,345))
