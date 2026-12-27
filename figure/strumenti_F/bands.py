import sys,cv2,numpy as np
def bands(path,box,mode='dark',thr=190,axis=0,gap=1):
    im=cv2.imread(path).astype(int); x0,y0,x1,y1=box; r=im[y0:y1,x0:x1]; lum=r.mean(2); sat=r.max(2)-r.min(2)
    m=(lum<thr) if mode=='dark' else (sat>thr) if mode=='color' else (lum>thr)
    p=m.sum(axis); out=[];s=None
    for i,v in enumerate(list(p)+[0]*(gap+1)):
        if v>0 and s is None: s=i
        if v==0 and s is not None:
            # chiudi solo se vuoto per 'gap' campioni
            if all(q==0 for q in list(p)[i:i+gap]) : out.append((s,i)); s=None
    off=(y0 if axis==1 else x0)
    return [(a+off,b+off) for a,b in out]
if __name__=='__main__':
    p=sys.argv[1]; box=tuple(map(int,sys.argv[2:6])); mode=sys.argv[6]; thr=int(sys.argv[7]); axis=int(sys.argv[8]) if len(sys.argv)>8 else 1
    print(bands(p,box,mode,thr,axis))
