from common import *
P='../w/fig/c11_c.png'; im=load(P)
T=[]
def t(box,s,**k): T.append(text_el(im,box,s,**k))
C=dict(mode='cyan',weight=600,color='#3fb8ee',fs=10.5,notl=True)
boxes=[('A',(14,69,27,81)),('B',(119,70,132,82)),('C1',(21,157,37,169)),('D1',(75,152,90,164)),('E1',(116,157,131,169))]
for s,b in boxes: t(b,s,**C)
for s,f in [('C',(32,173,38,180)),('D',(77,170,83,177)),('E',(113,174,119,181))]:
    t((f[0]-2,f[1]-2,f[2]+2,f[3]+2),s,fixed=f,color='#7a7a7a',weight=500,fs=10.0,notl=True)
G=dict(weight=500,thr=212,fs=10.0)
caps=[('Mappa',(112,243,150,258)),('di trasformazione',(112,256,205,271)),('Sagoma del dietro',(222,168,318,184))]
for s,b in caps: t(b,s,**G)
INS=inside_mask(P)
W_=dict(mode='light',thr=198,color='#ffffff',weight=500,inside=INS)
t((254,42,308,57),'Pantalone 1j',**W_); t((264,62,296,76),'dietro',**W_); t((262,108,276,136),'DF',rot=-90,**W_)
exc=[(x['x0']-1,x['y0']-1,x['x1']+1,x['y1']+1) for x in T if x['color']!='#ffffff']  # TIGHT
print(build('c11c',P,T,exc,'capo11_fig3.svg',dlum=222,dsat=45))
open('texts_c11c.txt','w').write('\n'.join(f"{x['s']}\t{x['x0']}\t{x['y0']}\t{x['x1']}\t{x['y1']}\t{x['fs']:.1f}" for x in T))
