import sys, numpy as np
from PIL import Image
a=np.array(Image.open(sys.argv[1]).convert('RGB')).astype(int)
s=a.reshape(-1,3)
# pixel piu' scuri per categoria: grigio / rosso / verde / blu
def top(name,m,key,n=3):
    idx=np.nonzero(m)[0]
    if len(idx)==0: print(name,'-'); return
    o=idx[np.argsort(key[idx])[:n]]
    print(name,len(idx),[tuple(int(v) for v in s[i]) for i in o])
mx=s.max(1); mn=s.min(1); sat=mx-mn
lum=s.sum(1)/3
top('grigio',(sat<12)&(lum<200),lum)
top('rosso',(s[:,0]>200)&(s[:,1]<150)&(s[:,2]<150),s[:,1]+s[:,2])
top('verde',(s[:,1]>s[:,0]+30)&(s[:,1]>s[:,2]+20),lum)
top('blu',(s[:,2]>s[:,0]+60),lum)
top('arancio',(s[:,0]>200)&(s[:,1]>90)&(s[:,1]<190)&(s[:,2]<90),lum)
