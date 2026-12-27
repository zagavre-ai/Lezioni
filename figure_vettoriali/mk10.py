import sys; sys.path.insert(0,'/home/user/w/vec')
from tab import *; from run11 import cmp
n='s10'; src=f'/home/user/w/figs/{n}.png'; im=cv2.imread(src); S=4
NV='#14204a'; DK='#161616'
cols=[(0,0,455,576),(460,0,928,576),(933,0,1422,576)]
txt=[
 [('H','Sviluppo con metodo F'),('H','(fianco che si muove)'),('B','Le linee di start sono:'),('B','- in verticale, il centro dietro;'),('B','- in orizzontale, il livello bacino.'),('B','Per eseguire il corretto sviluppo,'),('B','è necessario rispettare le aliquo-'),('B','te dello schema, sommando le'),('B','larghezze sul fianco.')],
 [('H','Sviluppo con metodo C'),('H','(centro dietro o davanti che si'),('H','muove)'),('B','Le linee di start sono:'),('B','- in verticale, il fianco;'),('B','- in orizzontale, il livello bacino.'),('B','Per eseguire il corretto sviluppo,'),('B','è necessario rispettare le aliquo-'),('B','te dello schema, sommando le'),('B','larghezze sul centro dietro.')],
 [('H','Sviluppo con metodo P'),('B','Le linee di start sono:'),('B','- in verticale, il centro ripresa;'),('B','- in orizzontale, il livello vita.'),('B','Per eseguire il corretto sviluppo,'),('B','è necessario rispettare le aliquo-'),('B','te di larghezza, equamente divi-'),('B','se sul fianco e sul centro dietro, e'),('B','le aliquote di lunghezza, somma-'),('B','te sul fondo.'),('B','Impiegando questo metodo, può'),('B','essere utilizzata come linea di'),('B','start orizzontale anche la linea del'),('B','bacino, ottenendo movimenti su'),('B','tutti i 4 lati, o la linea del fondo,'),('B','ottenendo movimenti su 3 lati.')]]
L=[]
for reg,lines in zip(cols,txt):
    bl=split_lines(im,*reg,len(lines))
    if len(bl)!=len(lines): print('MISMATCH',len(bl),len(lines),[b[3] for b in bl])
    for b,(k,t) in zip(bl,lines):
        L.append(dict(x=b[0]*S,y=b[1]*S,w=b[2]*S,h=b[3]*S,t=t,rot=0,col='dark',bold=(k=='H'),dcol=NV if k=='H' else DK,wt=500 if k=='B' else 700))
labs=[('start',(212,908,276,942),0),('centro dietro linea di start',(380,1190,412,1470),'btt'),('start',(625,898,688,930),0),('start',(505,1150,535,1215),'btt'),('start',(955,632,1018,668),0),('start',(1150,1055,1182,1125),'btt')]
for t,reg,r in labs:
    b=inkbox(n,reg,S=S,thr=110); L.append(dict(**b,t=t,rot=r,col='dark',bold=True,dcol=NV))
build('/home/user/w/vec/s10.svg',src,L,two=False) if False else None
import vecfig
vecfig.build('/home/user/w/vec/s10.svg',src,L,dark_thr2=150,dark_thr3=150,mid_col='#161616',dark_col='#161616',gauss=0.8,speckle=10,halo=0)
cmp('s10',None,0.5)
