from common import *
import common; common.MINLEN=2
P='../w/fig/c14_c.png'; im=load(P); H,W=im.shape[:2]
T=[]
def t(box,s,**k): T.append(text_el(im,box,s,**k))
C=dict(mode='cyan',weight=600,color='#3fb8ee',fs=10.5,notl=True)
Dk=dict(mode='dark',weight=500,thr=205,fs=10.5,notl=True)
cy=[('B1',(18,5,35,18)),('A',(173,12,186,25)),('A1',(235,12,252,25)),('E',(58,34,70,47)),('F',(131,39,143,52)),('D1',(241,226,258,239))]
gr=[('B',(42,5,54,17)),('C',(183,136,193,148)),('D',(209,233,220,245))]
for s,b in cy: t(b,s,**C)
for s,b in gr: t(b,s,**Dk)
G=dict(weight=500,thr=205,fs=12.6)
caps=[('Mappa di trasformazione per ottenere',(4,245,252,263)),('il motivo a portafoglio e la posizione',(9,261,247,279)),('della tasca a toppa',(64,277,193,295)),
 ('Sagoma del davanti',(412,245,548,263)),('Sagoma della tasca',(194,466,328,484)),('a toppa',(232,483,290,500)),('Sagoma del pannello a portafoglio',(375,500,602,518))]
for s,b in caps: t(b,s,**G)
exc=[(x['x0']-1,x['y0']-1,x['x1']+1,x['y1']+1) for x in T if x['color']!='#ffffff']  # TIGHT
res=build('c14c',P,T,exc,'capo14_fig2.svg',dark_col='#6a6a6a',red_col='auto',dlum=234,dsat=40)
s=open('capo14_fig2.svg').read()
labs=[dict(L,ang=-90) for L in light_labels(P)]
lab=''.join(label_svg(L,'DF') for L in labs)
s=s.replace('</svg>',lab+'\n</svg>'); open('capo14_fig2.svg','w').write(s); print(res)
open('texts_c14c.txt','w').write('\n'.join(f"{x['s']}\t{x['x0']}\t{x['y0']}\t{x['x1']}\t{x['y1']}\t{x['fs']:.1f}" for x in T))
