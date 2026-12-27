import sys; sys.path.insert(0,'/home/user/w/vec')
from vecfig import *; from run11 import cmp
import vecfig
n='s19'; src=f'/home/user/w/figs/{n}.png'; S=4
im=cv2.imread(src); up=cv2.resize(im,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
dk=((cv2.cvtColor(up,cv2.COLOR_BGR2GRAY)<170)&(blue_mask(up)==0)).astype(np.uint8)
D='#262626'
items=[('PE09P9808--05 A=140.000 L=1.593 WED OCT 15 10:09:28 2008',(50,40,1520,92),0,500),
('EFF=69.116% STYLE PE09P9808-T(40)',(50,98,1000,148),0,500),
('23123PXL • Lungh. 1256 mm • Alt. tessuto 1360 mm',(1570,40,2850,92),0,500),
('10-09-2008 • Efficienza 59,54%',(1570,98,2300,148),0,500),
('DAVANTI',(1418,895,1462,1100),'ttb',500),
('DIETRO',(815,342,925,378),0,500),
('CDT INT',(776,545,822,703),'btt',500),
('DAVANTI',(97,937,141,1107),'btt',500),
('TASCA',(222,1094,320,1130),0,500),('TASCA',(1247,1092,1345,1131),0,500),
('23123DV',(1740,388,1915,434),0,500),('XL',(1750,470,1808,508),0,500),('B',(1975,470,2012,508),0,500),
('23123DV',(2392,388,2566,434),0,500),('XL',(2402,470,2460,508),0,500),('A',(2626,470,2666,508),0,500),
('23049DT',(2254,794,2424,840),0,500),('XL',(2262,872,2322,914),0,500),('A',(2487,872,2527,914),0,500),
('23049DT',(1848,1029,2016,1075),0,500),('XL',(1856,1108,1914,1151),0,500),('B',(2081,1108,2119,1151),0,500)]
L=[]
for t,reg,r,wt in items:
    b=inkbox(n,reg,thr=205 if reg[1]<150 else 170); L.append(dict(**b,t=t,rot=r,col='dark',dcol=D,wt=wt))
    if reg[1]<150: L.append(dict(x=b['x']+b['w'],y=b['y']-S,w=12*S,h=b['h']+2*S,t='',rot=0,col='dark',dcol=D,skip=True))
# diagonal 'VALE X ESTERNO E INTERNO'
cx,cy,ang,Ln,Hh=463*1.0,953*1.0,-45.0,713.0,33.0
th=np.radians(ang); ax=np.array([np.cos(th),np.sin(th)]); nr=np.array([-ax[1],ax[0]])
nn,lab,st,_=cv2.connectedComponentsWithStats(dk)
ys,xs=np.mgrid[0:dk.shape[0],0:dk.shape[1]]
u=((xs/S-cx)*ax[0]+(ys/S-cy)*ax[1]); v=((xs/S-cx)*nr[0]+(ys/S-cy)*nr[1])
strip=(abs(u)<Ln/2+10)&(abs(v)<22)
cand=np.unique(lab[strip&(dk>0)]); keep=np.zeros_like(dk,bool)
for c in cand:
    if c==0: continue
    x,y,w,h,a=st[c]
    if max(w,h)<50*S: keep|=(lab==c)
sel=keep&strip&(dk>0)
yy,xx=np.nonzero(sel); print('diag px',len(xx))
uu=u[sel];vv=v[sel]; print('u',uu.min(),uu.max(),'v',vv.min(),vv.max())
cu=(uu.min()+uu.max())/2; cv_=(vv.min()+vv.max())/2
L.append(dict(rot='free',pts=(xx,yy),t='VALE X ESTERNO E INTERNO',cx=cx+cu*ax[0]+cv_*nr[0],cy=cy+cu*ax[1]+cv_*nr[1],L=float(uu.max()-uu.min()),H=float(vv.max()-vv.min()),ang=ang,col='dark',dcol=D,bold=False))
vecfig.build('/home/user/w/vec/s19.svg',src,L,dark_thr2=210,dark_thr3=115,mid_col='#5a5a5a',dark_col='#1c1c1c',gauss=0.8,speckle=12,halo=0)
cmp('s19',(0,0,1600,400),0.7)
