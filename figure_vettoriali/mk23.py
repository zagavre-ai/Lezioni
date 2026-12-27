import sys; sys.path.insert(0,'/home/user/w/vec')
from tab import *; from run11 import cmp
import vecfig
n='s23'; src=f'/home/user/w/figs/{n}.png'; im=cv2.imread(src)
BL='#1b9ad8'; GR='#4d4d4d'
g=lambda t:(t,GR); b=lambda t:(t,BL)
c1=[[b('Simbolo'),g(' che indica una '),b('disposizione')],[b('a taglie libere.'),g(' Il simbolo è costituito')],[g('da tre lettere T (iniziale della parola')],[g('"taglie") in carattere maiuscolo, disposte')],[g('orizzontalmente, in modo parallelo e con')],[g('versi contrari.')]]
c2=[[b('Simbolo'),g(' che indica una '),b('disposizione a')],[b('taglie opposte.'),g(' Il simbolo è costituito')],[g('da due lettere T (iniziale della parola')],[g('"taglie") in carattere maiuscolo, disposte')],[g('orizzontalmente, in modo parallelo e con')],[g('versi contrari.')]]
c3=[[b('Simbolo'),g(' che indica una '),b('disposizione a')],[b('taglie obbligate.'),g(' Il simbolo è costituito')],[g('da due lettere T (iniziale della parola')],[g('"taglie") in carattere maiuscolo, disposte')],[g('orizzontalmente, in modo parallelo e con lo')],[g('stesso verso.')]]
k1=[[g('Esempio di '),b('piazzamento'),g(' con disposizione')],[g('a '),b('taglie libere.')]]
k2=[[g('Esempio di '),b('piazzamento'),g(' con disposizione')],[g('a '),b('taglie opposte.')]]
k3=[[g('Esempio di '),b('piazzamento'),g(' con disposizione a')],[b('taglie obbligate.')]]
regs=[((50,455,900,760),c1),((912,455,1740,760),c2),((1775,455,2670,760),c3),((50,1525,900,1650),k1),((912,1525,1740,1650),k2),((1775,1525,2670,1650),k3)]
L=[];X=[]
def lines_in(reg,N):
    # dark OR blue text (any non-white)
    r=im[reg[1]:reg[3],reg[0]:reg[2]]; gg=cv2.cvtColor(r,cv2.COLOR_BGR2GRAY)
    tmp=np.where(gg<200,0,255).astype(np.uint8); tmp3=cv2.cvtColor(tmp,cv2.COLOR_GRAY2BGR)
    return split_lines(tmp3,0,0,tmp3.shape[1],tmp3.shape[0],N,thr=128,minsep=20)
for reg,lines in regs:
    bl=lines_in(reg,len(lines))
    for bx,sp in zip(bl,lines):
        bx=(bx[0]+reg[0],bx[1]+reg[1],bx[2],bx[3])
        L.append(dict(x=bx[0],y=bx[1],w=bx[2],h=bx[3],t='',rot=0,col='dark',thr=200,skip=True))
        X.append(fit_text(sp,bx,weight=400))
nums=[('42',(335,955,415,1025),0),('40',(525,955,615,1025),180),('40',(330,1235,415,1305),0),('42',(525,1235,615,1305),180),
('42',(1205,935,1290,1000),180),('42',(1398,935,1485,1000),180),('40',(1205,1250,1290,1320),0),('40',(1398,1250,1485,1320),0),
('42',(2080,968,2165,1038),0),('42',(2265,968,2350,1038),0),('40',(2080,1250,2165,1323),0),('40',(2265,1250,2350,1323),0)]
bm=blue_mask(im)
for t,reg,r in nums:
    sub=bm[reg[1]:reg[3],reg[0]:reg[2]]; ys,xs=np.nonzero(sub); assert len(xs)>20,(t,reg)
    bx=(int(reg[0]+xs.min()),int(reg[1]+ys.min()),int(xs.max()-xs.min()+1),int(ys.max()-ys.min()+1))
    L.append(dict(x=bx[0],y=bx[1],w=bx[2],h=bx[3],t='',rot=0,col='blue',skip=True))
    s_=fit_text([(t,BL)],bx,weight=400)
    if r: s_=f'<g transform="rotate(180 {bx[0]+bx[2]/2:.1f} {bx[1]+bx[3]/2:.1f})">{s_}</g>'
    X.append(s_)
vecfig.build_color('/home/user/w/vec/s23.svg',src,L,extra_svg=''.join(X),blue_sep=True,erase_thr=200,erase_pad=3,norm_bg=(255,255,255),bg_cut=226)
cmp('s23',(0,0,2697,1659),0.5)
