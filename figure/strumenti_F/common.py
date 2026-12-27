import sys; sys.path.insert(0,'/tmp/claude-0/s/789085504620/scratchpad/tools')
from tr import *

def big_blue(M, minarea=400):
    bl=M['blue'].astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(bl,connectivity=8)
    big=np.zeros(bl.shape,bool)
    for i in range(1,n):
        if st[i][4]>minarea: big|=(lab==i)
    return big

def inside_mask(imgpath):
    im=load(imgpath); M=masks(im); big=big_blue(M)
    fm=cv2.morphologyEx(big.astype(np.uint8)*255,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
    return cv2.erode(fm,np.ones((3,3),np.uint8))>0

MINLEN=5
def build(name, imgpath, texts, exclude, out, fill='#5bc5f2', dark_col='#6a6a6a', red_col='#e0343c', grain=True, eps_fill=0.8, extra_excl_dark=None, dlum=205, dsat=50, ow=1.0, dgr=165, eps=0.7, wscale=1.0, wmax=9.0):
    im=load(imgpath); H,W=im.shape[:2]; M=masks(im)
    big=big_blue(M)
    if red_col=='auto':
        px=im[M['red']][:,::-1].astype(int)
        if len(px): d=px[:,0]-px[:,1]; s=px[np.argsort(-d)[:max(5,len(px)//30)]]; red_col='#%02x%02x%02x'%tuple(int(v) for v in s.mean(0))
        else: red_col='#e0343c'
    if dark_col=='auto':
        px=im[M['dark']][:,::-1].astype(int); s=px[np.argsort(px.sum(1))[:max(5,len(px)//20)]]; v=s.mean(0).round().astype(int); dark_col='#%02x%02x%02x'%tuple(int(x) for x in v)
    print('colori',dark_col,red_col)
    # riempimento: chiudi i buchi interni (testo bianco, linee) riempiendo
    fm=cv2.morphologyEx(big.astype(np.uint8)*255,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
    # bordo a sub-pixel: campo 'azzurrità' ingrandito 4x, soglia a meta' fra bianco e azzurro
    F=4
    bl=np.clip((im[...,0].astype(float)-im[...,2].astype(float))/151.0,0,1)
    bl=np.where(cv2.dilate(fm,np.ones((5,5),np.uint8))>0,bl,0)
    up=cv2.resize(bl,None,fx=F,fy=F,interpolation=cv2.INTER_CUBIC)
    # buchi interni (testo bianco, filo) riempiti
    bin_=(up>0.5).astype(np.uint8)*255
    cs,h=cv2.findContours(bin_,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    polys=[(cv2.approxPolyDP(c,eps_fill*F*0.6,True).reshape(-1,2).astype(float)+0.5)/F for c in cs if cv2.contourArea(c)>200*F*F]
    body=''.join(f'<path d="{poly_path(p+0.0,True)}" fill="{fill}" stroke="{dark_col}" stroke-width="{ow}" stroke-linejoin="round"/>' for p in polys)
    # linee scure: contorni + linee del filo dentro il blu
    dil=cv2.dilate(fm,np.ones((3,3),np.uint8))>0
    dk=((M['lum']<dlum)&(M['sat']<dsat)&~M['blue']) & ~(cv2.erode(fm,np.ones((5,5),np.uint8))>0)
    fb=(cv2.dilate(fm,np.ones((7,7),np.uint8))>0)&~(cv2.erode(fm,np.ones((5,5),np.uint8))>0)
    dk=dk&~fb
    dk=region(dk,exclude)
    d,n1=stroke_layer(dk,dark_col,im=im,kind='dark',step=0.25,eps=eps,min_len=MINLEN,wscale=wscale,wmax=wmax)
    ins=cv2.erode(fm,np.ones((7,7),np.uint8))>0
    blf=np.clip((im[...,0].astype(float)-im[...,2].astype(float))/151.0,0,1)
    gm=ins&(blf<0.7)&(M['lum']<200)&~(M['lum']>215)
    gm=region(gm,exclude)
    gl,n3=stroke_layer(gm,dark_col,im=im,kind='grain',step=0.25,min_len=3)
    d+=gl
    rd=region(M['red'],exclude)
    r,n2=stroke_layer(rd,red_col,im=im,kind='red',step=0.25,min_len=1.2,wscale=wscale,wmax=wmax)
    body+=d+r+'<g>'+''.join(text_svg(t) for t in texts)+'</g>'
    open(out,'w').write(svg_doc(W,H,body))
    return W,H,n1,n2,len(polys)

def light_labels(imgpath, thr=198, minpx=12, dil=5, maxarea=900):
    """Etichette chiare (testo bianco) dentro le sagome azzurre: centro, angolo, lunghezza, spessore."""
    im=load(imgpath); M=masks(im); ins=inside_mask(imgpath)
    m=((M['lum']>thr)&ins).astype(np.uint8)*255
    d=cv2.dilate(m,np.ones((dil,dil),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(d)
    out=[]
    for i in range(1,n):
        pm=(l==i)&(m>0)
        if pm.sum()<minpx: continue
        ys,xs=np.nonzero(pm); pts=np.stack([xs+0.5,ys+0.5],1)
        c=pts.mean(0); u,s,vt=np.linalg.svd(pts-c,full_matrices=False); ax=vt[0]
        if ax[1]>0 or (ax[1]==0 and ax[0]<0): ax=-ax   # verso: verso l'alto/destra
        proj=(pts-c)@ax; perp=(pts-c)@np.array([-ax[1],ax[0]])
        ang=float(np.degrees(np.arctan2(ax[1],ax[0])))
        out.append(dict(cx=float(c[0]),cy=float(c[1]),ang=ang,L=float(proj.max()-proj.min()+1),h=float(perp.max()-perp.min()+1),n=int(pm.sum())))
    return out

def label_svg(lb, s, color='#ffffff', weight=500, family="Figtree, sans-serif"):
    fs=lb['h']/0.72
    # centro del riquadro dell'inchiostro lungo l'asse
    return (f'<text transform="translate({lb["cx"]:.2f} {lb["cy"]:.2f}) rotate({lb["ang"]:.1f})" x="0" y="{lb["h"]/2:.2f}" text-anchor="middle" '
            f'font-size="{fs:.1f}" font-weight="{weight}" fill="{color}" textLength="{lb["L"]:.1f}" lengthAdjust="spacingAndGlyphs">{s}</text>')
