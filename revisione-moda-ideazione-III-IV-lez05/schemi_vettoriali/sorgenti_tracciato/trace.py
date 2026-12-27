import cv2,numpy as np,math,json,sys
from skimage.morphology import skeletonize
from scipy import ndimage as ndi
im=cv2.imread('/home/user/w/pptx/ppt/media/image17.jpeg')
H,W=im.shape[:2]
g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
bl=cv2.GaussianBlur(g,(0,0),8)
d=bl.astype(int)-g.astype(int)
redm=((im[:,:,2].astype(int)-im[:,:,1].astype(int))>45)&(g<150)
rgb=im[:,:,::-1].astype(float)
def clean(M,minA):
    M=M.astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(M,connectivity=8)
    keep=np.zeros(n,bool);keep[1:]=st[1:,4]>=minA
    return keep[lab].astype(np.uint8)
def hexc(c):return '#%02x%02x%02x'%tuple(int(round(v)) for v in c)
def gsmooth(P,s):
    if len(P)<5 or s<=0:return P
    r=int(3*s)+1
    k=np.exp(-0.5*(np.arange(-r,r+1)/s)**2);k/=k.sum()
    Pp=np.pad(P,((r,r),(0,0)),mode='reflect',reflect_type='odd')
    return np.stack([np.convolve(Pp[:,i],k,mode='valid') for i in range(2)],1)
def walk(coords):
    S=set(map(tuple,coords))
    def nbrs(p):return [(p[0]+a,p[1]+b) for a in(-1,0,1) for b in(-1,0,1) if (a or b) and (p[0]+a,p[1]+b) in S]
    ends=[p for p in S if len(nbrs(p))<=1]
    start=ends[0] if ends else next(iter(S))
    path=[start];seen={start};cur=start
    while True:
        nx=[q for q in nbrs(cur) if q not in seen]
        if not nx:break
        nx.sort(key=lambda q:abs(q[0]-cur[0])+abs(q[1]-cur[1]))
        cur=nx[0];seen.add(cur);path.append(cur)
    return path
PCT={'c':-50,'1':60,'a':50,'2':50,'b':40,'3':0}
def thick_polys(T,level,MM=None):
    MM=T if MM is None else MM
    out=[]
    cs,hier=cv2.findContours(T,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    if hier is None:return out
    hier=hier[0]
    for i,c in enumerate(cs):
        dep=0;q=hier[i][3]
        while q!=-1:dep+=1;q=hier[q][3]
        if dep%2==1 or (level=='1' and cv2.contourArea(c)<20) or len(c)<2:continue
        parts=[c];j=hier[i][2]
        while j!=-1:
            if cv2.contourArea(cs[j])>=3:parts.append(cs[j])
            j=hier[j][0]
        x,y,w,h=cv2.boundingRect(c)
        mk=np.zeros((h,w),np.uint8)
        cv2.fillPoly(mk,[p-[x,y] for p in parts],1)
        sub=rgb[y:y+h,x:x+w];mm=mk&MM[y:y+h,x:x+w]
        if mm.sum()<3:mm=mk
        px=sub[mm>0]
        if len(px):
            if level!='3':
                l=px.sum(1);px=px[l>=np.percentile(l,PCT[level])] if PCT[level]>=0 else px[l<=np.percentile(l,-PCT[level])]
            col=px.mean(0)
        else:col=(60,60,60)
        ds=''
        for p in parts:
            a=cv2.approxPolyDP(p,0.45,True)[:,0,:].astype(float)
            if len(a)<2:continue
            ds+='M'+'L'.join('%.1f,%.1f'%(px+.5,py+.5) for px,py in a)+'Z'
        out.append(dict(L=level,k='T',x=x+w//2,c=hexc(col),d=ds))
    return out
def thin_polys(thin,level):
    out=[]
    dt=cv2.distanceTransform(thin,cv2.DIST_L2,5)
    sk=skeletonize(thin>0).astype(np.uint8)
    nb=(ndi.convolve(sk,np.ones((3,3)),mode='constant')-sk)*sk
    junc=(nb>=3)&(sk>0)
    jl=ndi.label(cv2.dilate(junc.astype(np.uint8),np.ones((3,3),np.uint8))&sk,structure=np.ones((3,3)))[0]
    br=sk.copy();br[jl>0]=0
    bl_,nbr=ndi.label(br,structure=np.ones((3,3)))
    objs=ndi.find_objects(bl_)
    jcent={i+1:c for i,c in enumerate(ndi.center_of_mass(np.ones_like(jl),jl,range(1,jl.max()+1)))} if jl.max() else {}
    # nearest-branch labelling for colour
    idx=ndi.distance_transform_edt(bl_==0,return_distances=False,return_indices=True)
    near=bl_[idx[0],idx[1]]
    near[thin==0]=0
    cnt=np.bincount(near.ravel(),minlength=nbr+1).astype(float)
    sums=[np.bincount(near.ravel(),weights=rgb[:,:,c].ravel(),minlength=nbr+1) for c in range(3)]
    for i in range(1,nbr+1):
        sl=objs[i-1]
        ys,xs=np.nonzero(bl_[sl]==i);ys+=sl[0].start;xs+=sl[1].start
        if len(ys)<2:continue
        path=walk(np.stack([ys,xs],1))
        P=np.array([(x+.5,y+.5) for y,x in path],float)
        for end in (0,1):
            y0,x0=path[0] if end==0 else path[-1]
            win=jl[max(0,y0-2):y0+3,max(0,x0-2):x0+3]
            ids=[v for v in np.unique(win) if v>0]
            if ids:
                cy,cx=jcent[ids[0]];q=np.array([[cx+.5,cy+.5]])
                P=np.vstack([q,P]) if end==0 else np.vstack([P,q])
        Wd=np.maximum(np.array([dt[y,x] for y,x in path])*2-1,1.0)
        Ps=gsmooth(P,1.6);Ps[0]=P[0];Ps[-1]=P[-1]
        wi=np.interp(np.linspace(0,1,len(Ps)),np.linspace(0,1,len(Wd)),Wd)
        wi=gsmooth(np.stack([wi,wi],1),2.0)[:,0]
        if np.hypot(*np.diff(Ps,axis=0).T).sum()<3 and len(path)<4:continue
        col=[sums[c][i]/cnt[i] for c in range(3)]
        t=np.gradient(Ps,axis=0);n=np.hypot(t[:,0],t[:,1]);n[n==0]=1;t/=n[:,None]
        nm=np.stack([-t[:,1],t[:,0]],1);h=wi[:,None]/2
        lft=Ps+nm*h;rgt=Ps-nm*h
        def cap(p,tv,hh,sgn):
            ncap=np.array([-tv[1],tv[0]])
            return [p+sgn*tv*hh*math.sin(math.pi*k/4)+ncap*hh*math.cos(math.pi*k/4) for k in range(1,4)]
        e=[*lft]+cap(Ps[-1],t[-1],h[-1][0],1)+list(rgt[::-1])+cap(Ps[0],t[0],h[0][0],-1)[::-1]
        a=cv2.approxPolyDP(np.array(e,np.float32).reshape(-1,1,2),0.12,True)[:,0,:]
        if len(a)<3:continue
        out.append(dict(L=level,k='t',x=int(Ps[:,0].mean()),c=hexc(col),d='M'+'L'.join('%.1f,%.1f'%tuple(q) for q in a)+'Z'))
    return out
levels=[('c',(d>25),2),('1',(g<110)|(d>22)|redm,6),('a',(d>30)|(g<130),3),('2',(d>40)|(g<150),5),('b',(d>55)|(g<120),4),('3',(g<110),4)]
import os
extra=[]
for nm in ('m1','m2','m3','m4','m5','m6'):
    if os.path.exists(nm+'.npy'):
        extra.append((nm,np.load(nm+'.npy')>0,1))
        PCT[nm]=-35 if nm in ('m1','m2') else -12
CLS=np.load('cls.npy')
# ---- greca / bande rosse (x>=1580): tracciato pulito a 4x sulla maschera rossa
xx=np.arange(W)[None,:]*np.ones((H,1))
redz=((im[:,:,2].astype(int)-im[:,:,1].astype(int))>45)&(g<150)&(xx>=1580)
redz=cv2.morphologyEx(redz.astype(np.uint8),cv2.MORPH_OPEN,np.ones((2,2),np.uint8))
n_,l_,st_,_=cv2.connectedComponentsWithStats(redz,connectivity=8)
kp=np.zeros(n_,bool);kp[1:]=st_[1:,4]>=60;redz=kp[l_].astype(np.uint8)
RZ=cv2.dilate(redz,np.ones((7,7),np.uint8))>0
np.save('RZ.npy',RZ)
soft=np.clip((148-g.astype(np.float32))/40,0,1)*RZ
up=cv2.resize(soft,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC)
bw=(up>0.5).astype(np.uint8)
cs_,h_=cv2.findContours(bw,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
GP=[]
if h_ is not None:
    h_=h_[0]
    for i,c in enumerate(cs_):
        dep=0;q=h_[i][3]
        while q!=-1:dep+=1;q=h_[q][3]
        if dep%2==1 or cv2.contourArea(c)<30:continue
        parts=[c];j=h_[i][2]
        while j!=-1:
            if cv2.contourArea(cs_[j])>=8:parts.append(cs_[j])
            j=h_[j][0]
        ds=''
        for p in parts:
            a=cv2.approxPolyDP(p,1.0,True)[:,0,:].astype(float)
            if len(a)<3:continue
            ds+='M'+'L'.join('%.2f,%.2f'%((px+.5)/4,(py+.5)/4) for px,py in a)+'Z'
        GP.append(dict(L='G',k='T',x=int(c[:,0,0].mean()/4),c='',d=ds))
    PB=cv2.morphologyEx(redz,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
    pk=(PB>0)&(g>=150)&((im[:,:,2].astype(int)-im[:,:,1].astype(int))>25)
    pcol=hexc(rgb[pk].mean(0)) if pk.any() else '#f0c4cc'
    cs2,h2=cv2.findContours(PB,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    PP=[]
    for c in cs2:
        if cv2.contourArea(c)<60:continue
        a=cv2.approxPolyDP(c,0.5,True)[:,0,:].astype(float)
        if len(a)>=3:PP.append(dict(L='P',k='T',x=int(a[:,0].mean()),c=pcol,d='M'+'L'.join('%.1f,%.1f'%(px+.5,py+.5) for px,py in a)+'Z'))
    GP=PP+GP
    print('pink',pcol,len(PP))
    dk=(soft>0.8)
    col=hexc(rgb[dk].mean(0)) if dk.any() else '#7a1f33'
    for p in GP:
        if p['L']=='G':p['c']=col
    print('greca polys',len(GP),col)
res=[]
for name,M,mina in levels+extra:
    M=clean(M,mina)
    if name!='G': M=M*(~RZ).astype(np.uint8)
    if name=='1':M=cv2.morphologyEx(M,cv2.MORPH_CLOSE,np.ones((2,2),np.uint8))
    T=cv2.morphologyEx(M,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
    T=clean(T,40)
    thin=M.copy();thin[cv2.dilate(T,np.ones((3,3),np.uint8))>0]=0
    thin=clean(thin,5)
    if name=='1':
        a=[];b=thin_polys(thin,name)
    else:
        a=[];b=[]
        for k in np.unique(CLS):
            Mk=(M&(cv2.dilate((CLS==k).astype(np.uint8),np.ones((3,3),np.uint8))>0)).astype(np.uint8)
            Mk=clean(Mk,mina)
            if Mk.sum():a+=thick_polys(Mk,name,Mk)
    print(name,M.sum(),T.sum(),thin.sum(),len(a),len(b))
    res+=a+b
res+=GP
json.dump(res,open('polys.json','w'))
