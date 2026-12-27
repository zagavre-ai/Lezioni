"""Confronto centro-linea: scheletro originale vs scheletro del SVG renderizzato (esclude testi e riempimenti)."""
import sys,cv2,numpy as np
sys.path.insert(0,'.')
from cmp import render
import os
def lines_mask(x, thr=int(os.environ.get("THR","228"))):
    b,g,r=[x[...,i].astype(int) for i in range(3)]
    lum=(b+g+r)/3; sat=np.max(x,2).astype(int)-np.min(x,2).astype(int)
    blue=(b-r>70)&(b>190)
    return (lum<thr)&~blue
def skel(m):
    u=cv2.resize(m.astype(np.uint8)*255,None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC); u=(u>110).astype(np.uint8)*255
    return cv2.ximgproc.thinning(u,thinningType=cv2.ximgproc.THINNING_ZHANGSUEN)>0
def main(png,svg,texts=None,out=None):
    im=cv2.imread(png); H,W=im.shape[:2]; r=render(svg,W,H,1)
    ex=np.zeros((H,W),bool)
    if texts:
        for ln in open(texts):
            p=ln.rstrip('\n').split('\t')
            if len(p)<6: continue
            x0,y0,x1,y1=[int(float(v)) for v in p[1:5]]; ex[max(0,y0-4):y1+5,max(0,x0-4):x1+5]=True
    a=lines_mask(im)&~ex; b=lines_mask(r)&~ex
    # rimuovi interni del blu (riempimento) -> lasciamo solo bordi/linee
    sa,sb=skel(a),skel(b)
    # distanze in px originali (scheletri a 3x)
    da=cv2.distanceTransform((~sb).astype(np.uint8),cv2.DIST_L2,3)/3.0
    db=cv2.distanceTransform((~sa).astype(np.uint8),cv2.DIST_L2,3)/3.0
    ya,xa=np.nonzero(sa); yb,xb=np.nonzero(sb)
    va=da[ya,xa]; vb=db[yb,xb]
    def rep(v): return f"mediana {np.median(v):.2f}px  p95 {np.percentile(v,95):.2f}px  >1.5px: {100*(v>1.5).mean():.1f}%  >2.0px: {100*(v>2.0).mean():.1f}%"
    print("orig->svg (originale coperto):",rep(va)); print("svg->orig (svg senza originale):",rep(vb))
    if out:
        vis=np.full((H*3,W*3,3),255,np.uint8)
        vis[sa]=(150,150,150); 
        m1=np.zeros_like(sa); m1[ya[va>1.5],xa[va>1.5]]=True; m2=np.zeros_like(sb); m2[yb[vb>1.5],xb[vb>1.5]]=True
        m1=cv2.dilate(m1.astype(np.uint8),np.ones((3,3),np.uint8))>0; m2=cv2.dilate(m2.astype(np.uint8),np.ones((3,3),np.uint8))>0
        vis[m1]=(0,0,255); vis[m2]=(255,100,0)
        cv2.imwrite(out,cv2.resize(vis,(W*2,H*2),interpolation=cv2.INTER_AREA))
if __name__=='__main__': main(*sys.argv[1:5])
