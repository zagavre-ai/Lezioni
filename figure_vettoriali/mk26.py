import sys; sys.path.insert(0,'/home/user/w/vec')
from vecfig import *; from run11 import cmp
D=json.load(open('/home/user/w/vec/s26_D.json'))
names={2:'CENTIMETRI',5:'DI',6:'SICUREZZA',3:'PERCENTUALE',4:'DIFETTOSITÀ',7:'LUNGHEZZA NETTA',9:'PIAZZAMENTO',12:'(A)',8:'(B)',10:'(B)',11:'(C)',13:'B',14:'+',15:'A',16:'+',17:'B',18:'+',19:'C',20:'=',23:'tessuto',21:'da',22:'acquistare',25:'CENTIMETRI',26:'DI',27:'SICUREZZA'}
L=[]
for i,t in names.items():
    g=D[i]; L.append(dict(x=g['x'],y=g['y'],w=g['w'],h=g['h'],t=t,rot=0,col='dark',bold=i in (13,14,15,16,17,18,19,20,21,22,23),wt=600))
for t,reg in [('CIMOSA',(2540,22,2625,42)),('CIMOSA',(2665,22,2752,42))]:
    b=inkbox('s26',reg,S=3,thr=130); L.append(dict(x=b['x']//3,y=b['y']//3,w=b['w']//3,h=b['h']//3,t=t,rot=0,col='dark',wt=600))
for t,reg in [('LUNGHEZZA PIAZZAMENTO',(2790,308,2812,596)),('LUNGHEZZA DEL MATERASSO',(2830,296,2855,590))]:
    b=inkbox('s26',reg,S=3,thr=140); L.append(dict(x=b['x']//3,y=b['y']//3,w=b['w']//3,h=b['h']//3,t=t,rot='btt',col='dark',wt=600))
for t,reg in [('ALTEZZA SICUREZZA',(2540,870,2752,896)),('ALTEZZA UTILE',(2548,940,2728,966)),('ALTEZZA DEL TESSUTO',(2518,1010,2782,1037))]:
    b=inkbox('s26',reg,S=3,thr=95); L.append(dict(x=b['x']//3,y=b['y']//3,w=b['w']//3,h=b['h']//3,t=t,rot=0,col='dark',thr=100,wt=500))
build_color('/home/user/w/vec/s26.svg','/home/user/w/figs/s26.png',L,blue_sep=True,erase_thr=175,erase_pad=4,blue_thr=(10,3,238),bcol_dark=False)
