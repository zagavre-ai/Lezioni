from common import *
P='../w/fig/c13_a.png'; im=load(P); H,W=im.shape[:2]
T=[]
def t(box,s,**k): T.append(text_el(im,box,s,**k))
G=dict(weight=500,thr=200); H1=dict(weight=800,thr=200,color='#4b9a95'); L1=dict(weight=600,thr=215)
spec=[('Plat',(0,4,47,24),H1),('Rappresentazione',(238,4,420,26),H1),('dei volumi',(238,27,345,44),H1),
 ('DAVANTI',(10,222,78,238),L1),('DIETRO',(8,470,68,485),L1),('DAVANTI',(238,459,306,474),L1),('DIETRO',(401,459,460,474),L1),
 ('Valore della vestibilità:',(238,516,440,535),G),('v.v. 0° (indicativa, essa va messa in',(238,537,545,558),G),('relazione al tipo di tessuto scelto)',(238,559,535,581),G)]
for s,b,k in spec: t(b,s,**k)
exc=[(x['x0']-1,x['y0']-1,x['x1']+1,x['y1']+1) for x in T if x['color']!='#ffffff']  # TIGHT
res=build('c13a',P,T,exc,'capo13_fig1.svg',dark_col='auto',red_col='auto',dlum=190,dsat=60,wscale=0.8)
s=open('capo13_fig1.svg').read()
s=s.replace('</svg>','<line x1="231.5" y1="0" x2="231.5" y2="%d" stroke="#8ec2bd" stroke-width="1.1"/>\n</svg>'%H)
open('capo13_fig1.svg','w').write(s); print(res)
open('texts_c13a.txt','w').write('\n'.join(f"{x['s']}\t{x['x0']}\t{x['y0']}\t{x['x1']}\t{x['y1']}\t{x['fs']:.1f}" for x in T))
