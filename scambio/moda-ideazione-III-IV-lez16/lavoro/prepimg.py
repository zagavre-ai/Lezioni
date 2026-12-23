import numpy as np, glob, os
from PIL import Image, ImageFilter
I='/work/img/'; O='/work/imgp/'
def bands(im,axis,thr=246,minlen=40):
    a=np.asarray(im.convert('L')).astype(np.uint8)
    nonwhite=(a<thr).sum(axis=1-axis if axis==0 else 0) if False else None
    # axis=0: split along vertical (rows); axis=1: columns
    if axis==0: prof=(a<thr).mean(axis=1)
    else: prof=(a<thr).mean(axis=0)
    on=prof>0.02; res=[];s=None
    for i,v in enumerate(on):
        if v and s is None: s=i
        if not v and s is not None:
            if i-s>=minlen: res.append((s,i))
            s=None
    if s is not None and len(on)-s>=minlen: res.append((s,len(on)))
    return res
def crop_bands(name,axis,out):
    im=Image.open(I+name).convert('RGB'); b=bands(im,axis)
    print(name,im.size,b)
    for k,(s,e) in enumerate(b):
        c=im.crop((0,s,im.width,e)) if axis==0 else im.crop((s,0,e,im.height))
        # rifila bordi bianchi
        a=np.asarray(c.convert('L'));ys,xs=np.where(a<246)
        c=c.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
        c.save(O+f'{out}_{k}.png');print('  ',out,k,c.size)
crop_bands('s03_2.jpg',0,'s03')
crop_bands('s04_2.jpg',1,'s04')
crop_bands('s05_2.jpg',0,'s05')
crop_bands('s07_2.jpg',0,'s07')
crop_bands('s13_2.jpg',1,'s13')
