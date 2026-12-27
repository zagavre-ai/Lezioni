import cv2,numpy as np,sys,json
im=cv2.imread('/home/user/w/pptx/ppt/media/image17.jpeg')
H,W=im.shape[:2]
K=int(sys.argv[1]) if len(sys.argv)>1 else 28
g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY);bl=cv2.GaussianBlur(g,(0,0),8);d=bl.astype(int)-g.astype(int)
redm=((im[:,:,2].astype(int)-im[:,:,1].astype(int))>45)&(g<150)
M=((g<110)|(d>22)|redm).astype(np.uint8)
T=cv2.morphologyEx(M,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
n,lb_,st,_=cv2.connectedComponentsWithStats(T,connectivity=8)
keep=np.zeros(n,bool);keep[1:]=st[1:,4]>=40;T=keep[lb_[...]].astype(np.uint8)
M[cv2.dilate(T,np.ones((3,3),np.uint8))>0]=0
M=cv2.dilate(M,np.ones((3,3),np.uint8))
src=cv2.inpaint(im,M*255,5,cv2.INPAINT_TELEA)
sm=cv2.pyrMeanShiftFiltering(src,5,7)
sm=cv2.GaussianBlur(sm,(0,0),1.2)
cv2.imwrite('fillsrc.png',sm)
lab=cv2.cvtColor(sm,cv2.COLOR_BGR2LAB).astype(np.float32)
rng=np.random.RandomState(1)
flat=lab.reshape(-1,3)
samp=flat[rng.choice(len(flat),200000,replace=False)]
crit=(cv2.TERM_CRITERIA_EPS+cv2.TERM_CRITERIA_MAX_ITER,40,0.5)
_,_,cen=cv2.kmeans(samp,K,None,crit,3,cv2.KMEANS_PP_CENTERS)
dist=((flat[:,None,:]-cen[None,:,:])**2).sum(2) if False else None
# assign in chunks
lb=np.zeros(len(flat),np.uint8)
for i in range(0,len(flat),400000):
    c=flat[i:i+400000];lb[i:i+400000]=np.argmin(((c[:,None,:]-cen[None])**2).sum(2),1)
lb=lb.reshape(H,W)
lb=cv2.medianBlur(lb,5)
labbg=cv2.cvtColor(cv2.GaussianBlur(im,(0,0),1.0),cv2.COLOR_BGR2LAB).astype(np.float32)
bgc=np.median(labbg[:60,:].reshape(-1,3),0)
F=(np.sqrt(((labbg-bgc)**2).sum(2))>5.0)|(M>0)
F=cv2.morphologyEx(F.astype(np.uint8),cv2.MORPH_OPEN,np.ones((2,2),np.uint8))
n_,l_,st_,_=cv2.connectedComponentsWithStats(F,connectivity=8)
kp=np.zeros(n_,bool);kp[1:]=st_[1:,4]>=40;F=kp[l_].astype(np.uint8)
inv=(F==0).astype(np.uint8)
n_,l_,st_,_=cv2.connectedComponentsWithStats(inv,connectivity=4)
bgc_=set(np.unique(np.concatenate([l_[0],l_[-1],l_[:,0],l_[:,-1]])))
big=np.zeros(n_,bool)
for i in range(1,n_):
    if i in bgc_ or st_[i,4]>3000:big[i]=True
big[0]=False
F=np.where(big[l_],0,1).astype(np.uint8)
np.save('F.npy',F)
lb=lb.copy();lb[F==0]=K
# coarse ink classes
cen8=cv2.kmeans(cen.astype(np.float32),min(10,K),None,(cv2.TERM_CRITERIA_EPS+cv2.TERM_CRITERIA_MAX_ITER,50,0.1),5,cv2.KMEANS_PP_CENTERS)[1].ravel()
np.save('cls.npy',np.append(cen8,50)[lb].astype(np.uint8))
cols=[]
areas=np.bincount(lb.ravel(),minlength=K+1)
src_rgb=sm[:,:,::-1].astype(float)
for k in range(K+1):
    m=(lb==k)
    m=m&(F>0) if k<K else m
    cols.append(src_rgb[m].mean(0) if m.any() else (0,0,0))
bg=K
o=[]
def hexc(c):return '#%02x%02x%02x'%tuple(int(round(v)) for v in c)
o.append('<defs><filter id="sf" x="0" y="0" width="3196" height="1312" filterUnits="userSpaceOnUse"><feGaussianBlur stdDeviation="0.9"/></filter></defs>')
o.append('<rect width="3196" height="1312" fill="%s"/>'%hexc(cols[bg]))
o.append('<g id="colori" stroke="none" filter="url(#sf)">')
order=[k for k in np.argsort(-areas) if k!=bg and areas[k]>0]
# draw lighter/larger first
for k in order:
    m=(lb==k).astype(np.uint8)
    m=cv2.dilate(m,np.ones((3,3),np.uint8))&F
    cs,h=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    if h is None:continue
    h=h[0];ds=''
    for c in cs:
        if cv2.contourArea(c)<20:continue
        a=cv2.approxPolyDP(c,0.8,True)[:,0,:]
        if len(a)<3:continue
        ds+='M'+'L'.join('%d,%d'%(x,y) for x,y in a)+'Z'
    if ds:o.append('<path fill-rule="evenodd" fill="%s" d="%s"/>'%(hexc(cols[k]),ds))
o.append('</g>')
def grad(gid,x0,x1,y0,y1,step=6):
    seg=src_rgb[y0:y1,x0:x1]
    prof=np.median(seg,axis=0)
    prof=cv2.GaussianBlur(prof.astype(np.float32).reshape(1,-1,3),(0,0),sigmaX=4,sigmaY=0.1).reshape(-1,3)
    st=''
    for i in range(0,x1-x0,step):
        st+='<stop offset="%.4f" stop-color="%s"/>'%(i/(x1-x0-1),hexc(prof[i]))
    st+='<stop offset="1" stop-color="%s"/>'%hexc(prof[-1])
    return '<linearGradient id="%s" gradientUnits="userSpaceOnUse" x1="%d" y1="0" x2="%d" y2="0">%s</linearGradient>'%(gid,x0,x1,st)
o2=['<defs>'+grad('gcA',1590,2060,230,1090)+grad('gcB',2215,2650,470,620)+'</defs>']
o2.append('<g id="cilindri-sfumati" stroke="none" filter="url(#sf)">')
for gid,(x0,x1,y0,y1) in (('gcA',(1590,2060,190,1118)),('gcB',(2215,2650,440,636))):
    m=np.zeros((H,W),np.uint8);m[y0:y1,x0:x1]=1;m&=F
    m=cv2.erode(m,np.ones((3,3),np.uint8))
    cs,h=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    ds=''
    for c in cs:
        if cv2.contourArea(c)<50:continue
        a=cv2.approxPolyDP(c,0.8,True)[:,0,:]
        ds+='M'+'L'.join('%d,%d'%(x,y) for x,y in a)+'Z'
    o2.append('<path fill-rule="evenodd" fill="url(#%s)" d="%s"/>'%(gid,ds))
o2.append('</g>')
o+=o2
open('fill.svgfrag','w').write('\n'.join(o))
print(len('\n'.join(o)))
