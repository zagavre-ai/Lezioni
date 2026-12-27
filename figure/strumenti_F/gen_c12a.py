from common import *
P='../w/fig/c12_a.png'; im=load(P); H,W=im.shape[:2]
T=[]
def t(box,s,**k): T.append(text_el(im,box,s,**k))
G=dict(weight=500,thr=200)
H1=dict(weight=800,thr=200,color='#4b9a95')
spec=[('Plat',(0,4,45,25),H1),('Rappresentazione',(230,4,410,27),H1),('dei volumi',(230,27,340,46),H1),
 ('DAVANTI',(3,170,64,188),dict(weight=600,thr=215)),('DIETRO',(3,353,58,369),dict(weight=600,thr=215)),
 ('DAVANTI',(240,367,306,381),dict(weight=600,thr=215)),('DIETRO',(383,367,441,381),dict(weight=600,thr=215)),
 ('Valore della vestibilità:',(230,408,440,427),G),('v.v. 0° (indicativa, essa va mes-',(230,429,510,450),G),('sa in relazione al tipo di tessuto',(230,452,515,473),G),('scelto)',(230,474,305,495),G)]
for s,b,k in spec: t(b,s,**k)
exc=[(x['x0']-1,x['y0']-1,x['x1']+1,x['y1']+1) for x in T if x['color']!='#ffffff']  # TIGHT
ex_extra=''
res=build('c12a',P,T,exc,'capo12_fig1.svg',dark_col='auto',red_col='auto',dlum=190,dsat=60,wscale=0.55,wmax=1.8)
s=open('capo12_fig1.svg').read()
s=s.replace('</svg>','<line x1="228.5" y1="0" x2="228.5" y2="%d" stroke="#98c5c2" stroke-width="1.1"/>\n</svg>'%H)
open('capo12_fig1.svg','w').write(s); print(res)
open('texts_c12a.txt','w').write('\n'.join(f"{x['s']}\t{x['x0']}\t{x['y0']}\t{x['x1']}\t{x['y1']}\t{x['fs']:.1f}" for x in T))
