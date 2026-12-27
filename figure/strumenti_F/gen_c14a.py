from common import *
P='../w/fig/c14_a.png'; im=load(P); H,W=im.shape[:2]
T=[]
def t(box,s,**k): T.append(text_el(im,box,s,**k))
G=dict(weight=500,thr=200); H1=dict(weight=800,thr=200,color='#4b9a95'); L1=dict(weight=600,thr=215)
spec=[('Plat',(0,4,50,24),H1),('Rappresentazione',(240,4,410,26),H1),('dei volumi',(240,27,345,44),H1),
 ('DAVANTI',(10,278,80,293),L1),('DIETRO',(10,542,72,558),L1),
 ('Valore della vestibilità:',(240,514,466,533),G),('v.v. 0° (indicativa, essa va',(240,536,466,557),G),('messa in relazione al tipo',(240,558,466,579),G),('di tessuto scelto)',(240,580,466,602),G)]
for s,b,k in spec: t(b,s,**k)
exc=[(x['x0']-1,x['y0']-1,x['x1']+1,x['y1']+1) for x in T if x['color']!='#ffffff']  # TIGHT
res=build('c14a',P,T,exc,'capo14_fig1.svg',dark_col='auto',red_col='auto',dlum=228,dsat=80,wscale=0.8)
s=open('capo14_fig1.svg').read()
s=s.replace('</svg>','<line x1="234.5" y1="0" x2="234.5" y2="%d" stroke="#8fc0bc" stroke-width="1.1"/>\n</svg>'%H)
open('capo14_fig1.svg','w').write(s); print(res)
open('texts_c14a.txt','w').write('\n'.join(f"{x['s']}\t{x['x0']}\t{x['y0']}\t{x['x1']}\t{x['y1']}\t{x['fs']:.1f}" for x in T))
