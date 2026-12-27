import cv2,numpy as np,re
from scipy import ndimage as ndi
SRC='/home/user/w/pptx/ppt/media/image16.jpeg'
g=cv2.imread(SRC,0); H,W=g.shape
K=4; THR=110; EPS=0.45*K; MINA=1.2*K*K
ink=g<THR
dt=ndi.distance_transform_edt(ink)
# --- lines drawn as true elements (removed from the trace) ---
RL=dict(L=354.65,R=1617.64,T=167.44,B=1326.22)
SR=dict(L=1633.8,R=2054.04,T=167.93,B=368.21)
DT=dict(L=364.63,R=1608.88,T=174.6,B=1317.8)
rem=np.zeros((H,W),bool)
def band(x0,y0,x1,y1,hw=1.9):
    m=np.zeros((H,W),np.uint8)
    cv2.rectangle(m,(int(x0-hw),int(y0-hw)),(int(x1+hw),int(y1+hw)),1,-1)
    return m.astype(bool)
def vline(x,y0,y1,hw=1.9): 
    r=np.zeros((H,W),bool); r[int(y0-hw):int(y1+hw)+1,int(x-hw):int(x+hw)+1]=True; return r
def hline(y,x0,x1,hw=1.9):
    r=np.zeros((H,W),bool); r[int(y-hw):int(y+hw)+1,int(x0-hw):int(x1+hw)+1]=True; return r
for d_,hw in ((RL,1.9),(DT,1.9)):
    rem|=vline(d_['L'],d_['T'],d_['B'],hw)|vline(d_['R'],d_['T'],d_['B'],hw)|hline(d_['T'],d_['L'],d_['R'],hw)|hline(d_['B'],d_['L'],d_['R'],hw)
rem[160:185,940:1200]=False; rem[1300:1340,740:1390]=False
rem|=vline(SR['L'],SR['T'],SR['B'])|vline(SR['R'],SR['T'],SR['B'])|hline(SR['T'],SR['L'],SR['R'])|hline(SR['B'],SR['L'],SR['R'])
# text
rem[1555:1650,1890:2110]=True
# but text must be fully removed
rem[1555:1650,1890:2110]=True
np.save('/tmp/rem.npy',rem)
o3=cv2.imread(SRC)
b_,g_,r_=[o3[...,i].astype(int) for i in range(3)]
red=((r_-g_>70)&(r_-b_>50)); red=cv2.morphologyEx(red.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))>0
gg=g.copy(); gg[rem]=255; gg[red]=255
def trace(mask_big,eps=EPS,mina=MINA):
    cn,_=cv2.findContours(mask_big.astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); out=[]
    for c in cn:
        if len(c)<3 or abs(cv2.contourArea(c))<mina: continue
        ap=cv2.approxPolyDP(c,eps,True)[:,0,:].astype(float)
        if len(ap)<3: continue
        p=(ap+0.5)/K; out.append('M'+'L'.join('%.2f,%.2f'%(x,y) for x,y in p)+'Z')
    return ' '.join(out)
redbig=cv2.resize(red.astype(np.float32),(W*K,H*K),interpolation=cv2.INTER_CUBIC)>0.5
red_d=trace(redbig)
# hair tone layers (original grey values, kept above 110 so they never count as ink)
hz=np.zeros((H,W),bool); hz[0:300,900:1450]=True
gt=g.copy(); gt[~hz]=255; gt[red]=255; gt[((r_-b_)>10)&(g>140)]=255; gt[rem]=255
gtb=cv2.resize(gt,(W*K,H*K),interpolation=cv2.INTER_CUBIC)
tone=''
for thr,col in ((215,'#d2d2d2'),(165,'#9c9c9c'),(130,'#7c7c7c')):
    tone+='<path fill="%s" fill-rule="evenodd" d="%s"/>\n'%(col,trace(gtb<thr))

big=cv2.resize(gg,(W*K,H*K),interpolation=cv2.INTER_CUBIC)
m=((big<THR)|np.kron((gg<THR).astype(np.uint8),np.ones((K,K),np.uint8)).astype(bool)).astype(np.uint8)
cnts,hier=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
parts=[];n=0
for c in cnts:
    a=abs(cv2.contourArea(c))
    if len(c)<3 or a<MINA: continue
    ap=cv2.approxPolyDP(c,EPS,True)[:,0,:].astype(float)
    if len(ap)<3: continue
    p=(ap+0.5)/K
    parts.append('M'+'L'.join('%.2f,%.2f'%(x,y) for x,y in p)+'Z'); n+=1
print('contours',n)
ink_d=' '.join(parts)
base=open('/home/user/w/vec/image16_base_fills.svg').read()
P=9.49
def dashline(x0,y0,x1,y1,phase_pos,vertical):
    # first dash center at phase_pos along axis
    st=y0 if vertical else x0
    off=(phase_pos-1.25-st)%P
    return '<path d="M%.2f,%.2f L%.2f,%.2f" stroke="#3a3a3a" stroke-width="1.5" fill="none" stroke-dasharray="2.5 %.2f" stroke-dashoffset="%.2f"/>'%(x0,y0,x1,y1,P-2.5,off)
els=[]
els.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="none" stroke="#111" stroke-width="2.2"/>'%(RL['L'],RL['T'],RL['R']-RL['L'],RL['B']-RL['T']))
els.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="none" stroke="#111" stroke-width="2.2"/>'%(SR['L'],SR['T'],SR['R']-SR['L'],SR['B']-SR['T']))
els.append(dashline(DT['L'],DT['T'],DT['L'],DT['B'],210.15,True))
els.append(dashline(DT['R'],DT['T'],DT['R'],DT['B'],280.47,True))
els.append(dashline(DT['L'],DT['T'],DT['R'],DT['T'],390.06,False))
els.append(dashline(DT['L'],DT['B'],DT['R'],DT['B'],381.9,False))
txt='<text x="1928" y="1613" font-family="Figtree, sans-serif" font-size="52" textLength="138" lengthAdjust="spacingAndGlyphs" fill="#1c1c1c">Dis. 4</text>'
# rects go right after white background (behind the body)
bgmark='<rect width="2350" height="1824" fill="#ffffff"/>'
assert bgmark in base
base=base.replace(bgmark,bgmark+'\n'+'\n'.join(els),1)
m60=((big<62)|np.kron((gg<62).astype(np.uint8),np.ones((K,K),np.uint8)).astype(bool))
ink60=trace(m60)
inkpath=tone+'<path fill="#ab3f38" fill-rule="evenodd" d="%s"/>\n'%red_d+'<path id="inchiostro_grigio" fill="#262626" fill-rule="evenodd" d="%s"/>\n'%ink_d+'<path id="inchiostro" fill="#0e0e0d" fill-rule="evenodd" d="%s"/>'%ink60
base=base.replace('</svg>',inkpath+'\n'+txt+'\n</svg>')
open('/home/user/w/vec/image16.svg','w').write(base)
