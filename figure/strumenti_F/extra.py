import sys,cv2,numpy as np
sys.path.insert(0,'.')
from cmp import render
png,svg=sys.argv[1:3]
im=cv2.imread(png); H,W=im.shape[:2]; r=render(svg,W,H)
def ink(x): return ((np.max(x,2).astype(int)-np.min(x,2).astype(int))>45)|(x.mean(2)<175)
a,b=ink(im),ink(r)
da=cv2.distanceTransform((~a).astype(np.uint8),cv2.DIST_L2,3); db=cv2.distanceTransform((~b).astype(np.uint8),cv2.DIST_L2,3)
for name,m in [('EXTRA(svg senza originale)',b&(da>1.5)),('MANCA(originale senza svg)',a&(db>1.5))]:
    mm=cv2.dilate(m.astype(np.uint8),np.ones((9,9),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(mm)
    L=sorted([(int(((l==i)&m).sum()),)+tuple(int(v) for v in st[i][:4]) for i in range(1,n)],reverse=True)[:int(sys.argv[3]) if len(sys.argv)>3 else 8]
    print(name,[(p,f'x{x}-{x+w} y{y}-{y+h}') for p,x,y,w,h in L])
