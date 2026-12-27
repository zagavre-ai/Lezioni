from common import *
P='../w/fig/c13_b.png'; im=load(P); H,W=im.shape[:2]
T=[]
def t(box,s,**k): T.append(text_el(im,box,s,**k))
C=dict(mode='cyan',weight=600,color='#3fb8ee',fs=10.0,notl=True)
Dk=dict(mode='dark',weight=500,thr=205,fs=10.0,notl=True)
cy=[('A',(5,90,15,101)),('C',(118,90,128,100)),('B2',(67,98,82,108)),('A1',(5,106,19,117)),('C1',(117,106,131,117)),('A',(180,268,190,279)),('C',(318,266,329,277)),('A1',(180,283,194,294)),('C1',(317,282,331,293)),('B2',(257,290,272,302))]
gr=[('B',(67,86,77,97)),('B1',(67,110,79,121)),('B',(257,262,268,273)),('B1',(258,277,270,288))]
for s,b in cy: t(b,s,**C)
for s,b in gr: t(b,s,**Dk)
G=dict(weight=500,thr=205,fs=10.4)
caps=[('Sagoma del davanti',(150,119,258,136)),('Mappa di trasformazione',(4,410,136,427),421.8),('del davanti',(36,427,104,437),434.0),('Sagoma del dietro',(372,307,472,324)),('Mappa di trasformazione',(196,586,327,603),597.8),('del dietro',(231,603,291,613),610.0)]
for c_ in caps:
    s,b=c_[0],c_[1]
    t(b,s,**(dict(G,base=c_[2]) if len(c_)>2 else G))
INS=inside_mask(P); W_=dict(mode='light',thr=198,color='#ffffff',weight=500,inside=INS)
t((203,57,256,72),'Pantalone 11',**W_); t((212,76,248,92),'davanti',**W_); t((422,243,478,258),'Pantalone 11',**W_); t((432,260,466,275),'dietro',**W_)
exc=[(x['x0']-1,x['y0']-1,x['x1']+1,x['y1']+1) for x in T if x['color']!='#ffffff']  # TIGHT
res=build('c13b',P,T,exc,'capo13_fig2.svg',dark_col='#808a94',red_col='auto',dlum=234,dsat=40,ow=0.6)
s=open('capo13_fig2.svg').read()
labs=[dict(cx=199.5,cy=68.8,ang=-90,L=9.5,h=6.2,n=0),dict(cx=413.5,cy=256.6,ang=-90,L=9.2,h=6.8,n=0)]
print(len(labs),[ (round(l['cx']),round(l['cy']),round(l['ang'])) for l in labs])
lab=''.join(label_svg(dict(L,ang=-90),'DF') for L in labs)
s=s.replace('</svg>',lab+'\n</svg>'); open('capo13_fig2.svg','w').write(s); print(res)
open('texts_c13b.txt','w').write('\n'.join(f"{x['s']}\t{x['x0']}\t{x['y0']}\t{x['x1']}\t{x['y1']}\t{x['fs']:.1f}" for x in T))
