# Vettorializzazione per tracciatura a strati di colore (potrace). uso: python3 vet.py imageN.png [scala]
import sys, numpy as np, potrace, time
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
def kmeans(a,k,seed=1,it=14):
    rng=np.random.default_rng(seed); C=a[rng.choice(len(a),min(k,len(a)),replace=False)].copy()
    for _ in range(it):
        L=((a[:,None,:]-C[None])**2).sum(2).argmin(1)
        for j in range(len(C)):
            m=a[L==j]
            if len(m): C[j]=m.mean(0)
    return C
def palette(im, k=7):
    a=np.asarray(im.convert('RGB')).astype(np.float32)
    g=np.abs(ndi.sobel(a.mean(2),0))+np.abs(ndi.sobel(a.mean(2),1))
    flat=(g<14).reshape(-1); px=a.reshape(-1,3)
    lum=px@np.array([.299,.587,.114]); sat=px.max(1)-px.min(1)
    Cf=kmeans(px[flat][::3],6)
    ln=(~flat)&((lum<150)|(sat>110))
    Cl=kmeans(px[ln][::2],6,seed=2) if ln.sum()>50 else np.zeros((0,3))
    C=[]
    for c in list(Cf)+list(Cl):
        if all(((c-q)**2).sum()>38**2 for q in C): C.append(c)
    C.append(np.array([255,255,255.]))
    return np.array(C)
INK=42
def trace(path, S=3, k=8, out=None):
    im=Image.open(path).convert('RGB'); W,H=im.size
    big=im.resize((W*S,H*S),Image.LANCZOS)
    arr=np.asarray(big).astype(np.float32)
    C=palette(im,k)
    lum0=C@np.array([.299,.587,.114]); wi0=int(np.argmax(lum0)); nw=[j for j in range(len(C)) if j!=wi0]
    V=255-arr; Vn=np.linalg.norm(V,axis=2)
    CV=255-C[nw]; CVn=CV/np.linalg.norm(CV,axis=1,keepdims=True)
    cs=(V@CVn.T)/(Vn[:,:,None]+1e-6)          # coseno: direzione dal bianco, invariante alla sfumatura
    lab=np.array(nw)[cs.argmax(2)]
    lab=np.where(Vn>=INK,lab,wi0)
    lum=C@np.array([.299,.587,.114]); order=np.argsort(-lum)
    paths=[]; t0=time.time()
    wi=int(np.argmax(lum)); cnt=np.bincount(lab.ravel(),minlength=len(C)); cnt[wi]=0
    def tr(m):
        bm=potrace.Bitmap(~m); pl=bm.trace(turdsize=S*S, alphamax=1.0, opticurve=True, opttolerance=0.5); d_=[]
        for cv in pl:
            sp=cv.start_point; d_.append(f"M{sp.x/S:.2f},{sp.y/S:.2f}")
            for sg in cv.segments:
                if sg.is_corner: d_.append(f"L{sg.c.x/S:.2f},{sg.c.y/S:.2f}L{sg.end_point.x/S:.2f},{sg.end_point.y/S:.2f}")
                else: d_.append(f"C{sg.c1.x/S:.2f},{sg.c1.y/S:.2f} {sg.c2.x/S:.2f},{sg.c2.y/S:.2f} {sg.end_point.x/S:.2f},{sg.end_point.y/S:.2f}")
            d_.append('Z')
        return ''.join(d_)
    for j in order:
        col=C[j]
        if lum[j]>245: continue
        m=(lab==j)
        if cnt[j]>0.02*lab.size and lum[j]>100: m=ndi.binary_dilation(m,iterations=1)
        if m.sum()<S*S*4: continue
        bm=potrace.Bitmap(~m)
        pl=bm.trace(turdsize=S*S, alphamax=1.0, opticurve=True, opttolerance=0.5)
        d_=[]
        for cv in pl:
            sp=cv.start_point; d_.append(f"M{sp.x/S:.2f},{sp.y/S:.2f}")
            for sg in cv.segments:
                if sg.is_corner: d_.append(f"L{sg.c.x/S:.2f},{sg.c.y/S:.2f}L{sg.end_point.x/S:.2f},{sg.end_point.y/S:.2f}")
                else: d_.append(f"C{sg.c1.x/S:.2f},{sg.c1.y/S:.2f} {sg.c2.x/S:.2f},{sg.c2.y/S:.2f} {sg.end_point.x/S:.2f},{sg.end_point.y/S:.2f}")
            d_.append('Z')
        paths.append((tuple(int(v) for v in col),''.join(d_)))
    bg=tuple(int(v) for v in C[order[0]])
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="#fff"/>'
    for col,d_ in paths: svg+=f'<path fill="rgb{col}" fill-rule="evenodd" d="{d_}"/>'
    svg+='</svg>'
    if out: open(out,'w').write(svg)
    return svg,time.time()-t0
if __name__=='__main__':
    s,t=trace(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 3,out=sys.argv[1].replace('.png','.svg').split('/')[-1])
    print(len(s)//1024,'KB',round(t,1),'s')
