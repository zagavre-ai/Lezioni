import cv2,numpy as np,sys,json
sys.path.insert(0,'/home/user/w/vec')
from vec2 import load,snap
from runvec import CFG
out={}
for n in CFG:
    b=n.split('.')[0]; o=load(n); H,W=o.shape[:2]
    r=cv2.imread(f'svg/{b}_r.png'); r=cv2.resize(r,(W*2,H*2),interpolation=cv2.INTER_AREA)
    O=cv2.resize(o,(W*2,H*2),interpolation=cv2.INTER_CUBIC)
    m=np.ones((H*2,W*2),bool)
    for p in CFG[n].get('photos',()):
        x,y,w,h=snap(o,p); m[y*2:(y+h)*2,x*2:(x+w)*2]=False
    go=cv2.cvtColor(O,cv2.COLOR_BGR2GRAY); gr=cv2.cvtColor(r,cv2.COLOR_BGR2GRAY)
    io=(go<150)&m; ir=(gr<150)&m
    if io.sum()<50: out[b]=None; continue
    dr=cv2.distanceTransform((~ir).astype(np.uint8),cv2.DIST_L2,3); do=cv2.distanceTransform((~io).astype(np.uint8),cv2.DIST_L2,3)
    # soglia 2 px originali = 4 px a scala 2
    a=float((dr[io]>4).mean()); c=float((do[ir]>4).mean())
    out[b]=dict(orig_lontano_da_resa=round(a,4),resa_lontano_da_orig=round(c,4),p99_orig=round(float(np.percentile(dr[io],99))/2,2),p99_resa=round(float(np.percentile(do[ir],99))/2,2))
    print(b,out[b],flush=True)
json.dump(out,open('metriche.json','w'),indent=1)
