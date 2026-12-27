import sys; sys.path.insert(0,'/home/user/w/vec')
from tab import *; from run11 import cmp
import vecfig
n='s32'; src=f'/home/user/w/figs/{n}.png'; im=cv2.imread(src); gray=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
F=1/0.5211952744961779
BL='#1b9ad8'; GR='#333333'; DK='#161616'
g=lambda t:(t,GR); b=lambda t:(t,BL)
L=[];X=[]
def ink(reg,thr=90,light=False):
    reg=[int(v) for v in reg]
    sub=gray[reg[1]:reg[3],reg[0]:reg[2]]; m=(sub>thr) if light else (sub<thr)
    m8=m.astype(np.uint8); nn,lb,st,_=cv2.connectedComponentsWithStats(m8)
    keep=np.zeros_like(m8)
    for i in range(1,nn):
        if st[i,2]<=48 and st[i,3]<=36 and st[i,4]>=6: keep[lb==i]=1
    if keep.sum()>8: m=keep>0
    ys,xs=np.nonzero(m); assert len(xs)>8,('noink',reg)
    return (int(reg[0]+xs.min()),int(reg[1]+ys.min()),int(xs.max()-xs.min()+1),int(ys.max()-ys.min()+1))
def lab(t,reg,col=DK,thr=90,light=False,wt=500,rot=0):
    bx=ink(reg,thr,light)
    L.append(dict(x=bx[0],y=bx[1],w=bx[2],h=bx[3],t='',rot=0,col='dark',thr=(200 if light else thr+30),skip=True,light=light))
    if rot:
        cx,cy=bx[0]+bx[2]/2,bx[1]+bx[3]/2; hb=(cx-bx[3]/2,cy-bx[2]/2,bx[3],bx[2])
        X.append(f'<g transform="rotate(-90 {cx:.1f} {cy:.1f})">'+fit_text([(t,col)],hb,weight=wt)+'</g>')
    else: X.append(fit_text([(t,col)],bx,weight=wt))
def centre(t,cx,cy,hw=36,hh=20,**k):
    cx*=F; cy*=F; lab(t,(cx-hw,cy-hh,cx+hw,cy+hh),**k)
for cx,cy in [(208,112),(208,215),(208,319),(208,409),(608,117),(608,244),(608,339),(608,436),
 (979,57),(1165,64),(979,100),(1165,105),(979,141),(1165,144),(979,180),(1165,186),
 (986,266),(1168,286),(986,308),(1168,328),(986,352),(1168,370),(986,404),(1168,408),
 (980,472),(1166,497),(980,519),(1166,538),(980,567),(1166,580),(980,619),(1166,621)]: centre('42',cx,cy,thr=60)
centre('cintura 42',270,470,hw=80); centre('cintura 42',678,498,hw=80)
for t,cx,cy in [('cintura 42',938,21),('cintura 42',938,32),('cintura 42',1147,250),('cintura 42',1147,259),('cintura 42',1147,462),('cintura 42',1147,472)]: centre(t,cx,cy,hw=55,hh=7,wt=400)
# headers (white)
lab('Piazzamento 1',(140*F,12*F,275*F,38*F),col='#ffffff',thr=215,light=True,wt=500)
lab('Piazzamento 2',(540*F,12*F,675*F,38*F),col='#ffffff',thr=215,light=True,wt=500)
for k,(y0,y1) in zip((3,4,5),((65,160),(285,375),(500,590))):
    lab(f'Piazzamento {k}',(858*F,y0*F,880*F,y1*F),col='#ffffff',thr=215,light=True,wt=500,rot=1)
def block(reg,N,lines):
    r=im[int(reg[1]):int(reg[3]),int(reg[0]):int(reg[2])]; gg=cv2.cvtColor(r,cv2.COLOR_BGR2GRAY)
    tmp=cv2.cvtColor(np.where(gg<205,0,255).astype(np.uint8),cv2.COLOR_GRAY2BGR)
    bl=cell_lines(tmp,0,0,tmp.shape[1],tmp.shape[0],thr=128,gap=1)
    bl=[b_ for b_ in bl if b_[3]>=6]
    if len(bl)!=N: print('MISMATCH',reg,len(bl),N,[b_[3] for b_ in bl])
    for bx,sp in zip(bl,lines):
        bx=(bx[0]+int(reg[0]),bx[1]+int(reg[1]),bx[2],bx[3])
        L.append(dict(x=bx[0],y=bx[1],w=bx[2],h=bx[3],t='',rot=0,col='dark',thr=205,skip=True))
        X.append(fit_text(sp,bx,weight=400))
block((22*F,555*F,335*F,645*F),4,[[g('Piazzamento di '),b('un capo'),g(' con tessuto')],[g('con diritto e rovescio ma '),b('senza verso'),g('.')],[g('Consumo: 1,14 m.')],[g('Grado di efficienza: 73,64%.')]])
block((422*F,555*F,740*F,645*F),4,[[g('Piazzamento di '),b('un capo'),g(' con tessuto')],[g('con diritto e rovescio e '),b('verso obbligato'),g('.')],[g('Consumo: 1,14 m.')],[g('Grado di efficienza: 73,64%.')]])
for (y0,y1),v in zip(((6,125),(226,335),(438,552)),(b('verso indifferente.'),b('verso semiobbligato.'),b('verso obbligato.'))):
    pre=[g('rovescio e ')] if v[0]=='verso indifferente.' else [g('rovescio e con ')]
    block((1272*F,y0*F,1485*F,y1*F),6,[[g('Piazzamento di '),b('due capi'),g(' della stessa')],[g('taglia, con tessuto '+('senza diritto e' if v[0]=='verso indifferente.' else 'con diritto e'))],pre+[v],[g('Consumo: 2,24 m.')],[g('Efficienza: 74,89%.')],[g('Consumo per capo: 1,12 m.')]])
vecfig.build_color('/home/user/w/vec/s32.svg',src,L,extra_svg=''.join(X),erase_thr=120,erase_pad=3,color_precision=6,layer_diff=24,speckle=30,flat=5,flat_k=6,flat_med=(41,15,1500),flat_minlen=22,line_thr=105,gauss=0.8)
cmp('s32',None,0.5)

# --- linee sottili lunghe (bordi delle celle e cornici): tracciate a parte, colore dall'originale
import re as _re
S3=3
upi=cv2.resize(im,None,fx=S3,fy=S3,interpolation=cv2.INTER_CUBIC); g3=cv2.cvtColor(upi,cv2.COLOR_BGR2GRAY); hsv3=cv2.cvtColor(upi,cv2.COLOR_BGR2HSV)
def longlines(mask,Lk=120):
    mh=cv2.morphologyEx(mask,cv2.MORPH_OPEN,np.ones((1,Lk),np.uint8)); mv=cv2.morphologyEx(mask,cv2.MORPH_OPEN,np.ones((Lk,1),np.uint8))
    ll=mh|mv
    thick=cv2.dilate(cv2.erode(mask,np.ones((13,13),np.uint8)),np.ones((15,15),np.uint8))
    return (ll&(1-thick)).astype(np.uint8)

colz=cv2.morphologyEx((hsv3[:,:,1]>38).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)); colz=cv2.morphologyEx(colz,cv2.MORPH_OPEN,np.ones((21,21),np.uint8)); colz=cv2.dilate(colz,np.ones((9,9),np.uint8))
teal=((hsv3[:,:,0]>75)&(hsv3[:,:,0]<105)&(hsv3[:,:,1]>25)&(g3<236)&(colz==0)).astype(np.uint8)
neutral=((hsv3[:,:,1]<35)&(g3<225)&(colz==0)).astype(np.uint8)
add=''
for mk_ in (teal,neutral):
    ll=longlines(mk_,Lk=90); ll=cv2.dilate(ll,np.ones((2,2),np.uint8))
    px=upi[ll>0]; c=np.median(px,0) if len(px) else np.array([128,128,128]); col='#%02x%02x%02x'%(int(c[2]),int(c[1]),int(c[0]))
    for dd,tr in vecfig.trace_binary(ll,col,S3,filter_speckle=6):
        add+=f'<path d="{dd}" fill="{col}" transform="scale({1/S3})"/>' if not tr else ''
sv=open('/home/user/w/vec/s32.svg').read(); i=sv.index('<text'); sv=sv[:i]+add+sv[i:]; open('/home/user/w/vec/s32.svg','w').write(sv)
print('linee sottili aggiunte',len(add)//1000,'KB')
