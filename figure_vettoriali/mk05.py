import sys; sys.path.insert(0,'/home/user/w/vec')
from tab import *; from run11 import cmp
n='s05'; im=cv2.imread(f'/home/user/w/figs/{n}.png'); H,W=im.shape[:2]
BL='#1a7fb8'; DK='#222222'
caps=[((60,910,850,1065),[[('Le ',DK),('linee di intersezione',BL),(' delimitano i',DK)],[('punti da sottoporre a spostamento.',DK)]]),
      ((985,880,1720,1065),[[('Per ottenere il ',DK),('nuovo punto',BL),(', a volte',DK)],[('occorre muoversi sia verticalmente',DK)],[('sia orizzontalmente.',DK)]]),
      ((1915,800,2780,1065),[[('È sicuramente preferibile evitare di',DK)],[('muoversi tutto intorno al prototipo,',DK)],[('quando è possibile muoversi da pochi',DK)],[('lati scegliendo le partenze giuste.',DK)]])]
L=[];X=[]
for reg,lines in caps:
    bl=cell_lines(im,*reg,thr=215,gap=6)
    print(len(bl),len(lines))
    for b,sp in zip(bl,lines):
        L.append(dict(x=b[0],y=b[1],w=b[2],h=b[3],t='',rot=0,col='dark',thr=232,skip=True))
        X.append(fit_text(sp,b,weight=400))
for t,reg in [('start',(2660,240,2790,300)),('start',(2430,665,2560,735))]:
    m=blue_mask(im); sub=m[reg[1]:reg[3],reg[0]:reg[2]]; ys,xs=np.nonzero(sub)
    b=(reg[0]+xs.min(),reg[1]+ys.min(),xs.max()-xs.min()+1,ys.max()-ys.min()+1); print(t,b)
    L.append(dict(x=b[0],y=b[1],w=b[2],h=b[3],t='',rot=0,col='blue',skip=True)); X.append(fit_text([(t,BL)],b,weight=400))
svg=build_color('/home/user/w/vec/s05.svg','/home/user/w/figs/s05.png',L,extra_svg=''.join(X),erase_pad=3,drop_base=False,bg='#f5f5f3',norm_bg=(245,245,243),color_precision=6,layer_diff=14)
svg=svg.replace('<rect width="2880" height="1136" fill="#fff"/>','<rect width="2880" height="1136" fill="#f5f5f3"/>'); open('/home/user/w/vec/s05.svg','w').write(svg)
cmp('s05',None,0.5)
