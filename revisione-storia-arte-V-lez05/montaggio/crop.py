import cv2,numpy as np,os
from PIL import Image,ImageFilter
S='/tmp/claude-0/s/390115630346/scratchpad/w/imgs/'
OUT='/tmp/w/build/img/'
def comps(path,min_area=3000):
    im=cv2.imread(path);m=(im.min(2)<238).astype('uint8')
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),'uint8'))
    k,lab,st,_=cv2.connectedComponentsWithStats(m)
    L=[tuple(int(v) for v in st[i][:4])+(int(st[i][4]),) for i in range(1,k) if st[i][4]>=min_area]
    return im,sorted(L,key=lambda c:-c[4])
def trim(c):
    m=(c.min(2)<235)
    def dens(a):return a.mean(1)
    r=dens(m);cdn=m.mean(0)
    ys=np.where(r>0.5)[0];xs=np.where(cdn>0.5)[0]
    c=c[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1] if len(ys) and len(xs) else c
    m=(c.min(2)<235);r=m.mean(1);h=len(r);i=int(h*0.6)
    while i<h-1:
        if r[i]<0.04 and r[i+1]<0.04:return c[:i]
        i+=1
    return c
def save(im,box,key,target=1500):
    x,y,w,h=box[:4];c=im[y:y+h,x:x+w]
    if key=='pensatore':
        c=im[0:372,40:307].copy();c[285:,0:62]=255
    c=trim(c) if key not in ('pensatore','bookmaker','ecce_puer') else c
    # toglie 1 px di bordo chiaro
    c=c[1:-1,1:-1] if min(c.shape[:2])>10 else c
    p=Image.fromarray(cv2.cvtColor(c,cv2.COLOR_BGR2RGB))
    sc=max(2.0,min(4.0,target/p.width))
    p=p.resize((int(p.width*sc),int(p.height*sc)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.6,percent=60,threshold=2))
    p.save(OUT+key+'.png');print(key,box[:4],'->',p.size)
M={'i-001':'beraud','i-005':'eiffel','i-007':'cartolina','i-009':'bagno','i-011':'jatte','i-013':'circo','i-014':'signac','i-017':'visione','i-020':'cristo','i-022':'davenire','i-025':'patate','i-028':'camera','i-031':'notte','i-033':'grano','i-036':'giocatori','i-037':'impiccato','i-039':'sainte','i-040':'bagnanti','i-043':'pensatore'}
for f,k in M.items():
    im,L=comps(S+f+'.jpg');save(im,L[0],k)
im,L=comps(S+'i-026.jpg');print('i-026',L)
im,L=comps(S+'i-044.jpg');print('i-044',L)
import json;json.dump({'i-026':L},open('/tmp/w/lav/c44.json','w'))
im=cv2.imread(S+'i-026.jpg')
save(im,(0,15,279,369),'autoritratto_cappello');save(im,(0,400,279,376),'autoritratto_orecchio');save(im,(383,12,257,371),'autoritratto_blu')
im=cv2.imread(S+'i-044.jpg')
im2=im.copy();im2[45:160,230:560]=255;save(im2,(33,8,411,593),'bookmaker');save(im,(586,58,411,530),'ecce_puer')
