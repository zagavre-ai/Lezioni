from common import *
P='../w/fig/c12_b.png'; im=load(P); H,W=im.shape[:2]
T=[]
def t(box,s,**k): T.append(text_el(im,box,s,**k))
G=dict(weight=500,thr=205,fs=11.4)
caps=[('Mappe di trasformazione',(68,478,245,499),dict(G,fs=12.0)),
 ('Sagome del davanti e del dietro: 1) paramontura tasca;',(311,429,596,445),dict(G,base=438.2)),
 ('2) baschina dietro n. 1; 3) sacco tasca grande; 4) parte inferiore',(311,442,640,457),dict(G,base=450.8)),
 ('del davanti n. 2; 5) controtasca; 6) baschina davanti n. 1; 7) parte',(311,455,650,469),dict(G,base=463.4)),
 ('inferiore del dietro n. 2; 8) sacco tasca piccola; 9) bottoniera;',(311,467,625,482),dict(G,base=476.0)),
 ('10) sottobottoniera; 11) balza n. 1; 12) balza n. 2.',(311,481,560,494),dict(G,base=488.6))]
for s,b,k in caps: t(b,s,**k)
nums={'1':(344,74,350,83),'2':(556,93,563,101),'3':(665,89,672,97),'4':(433,165,440,174),'5':(536,159,543,168),'6':(665,166,672,174),'7':(444,242,451,253),'8':(555,246,563,256),'9':(594,241,602,252),'10':(642,242,655,253),'11':(631,328,643,338),'12':(665,407,678,418)}
for s,f in nums.items(): t((f[0]-2,f[1]-2,f[2]+2,f[3]+2),s,fixed=f,color='#6b6b6f',weight=500,notl=False)
exc=[(x['x0']-3,x['y0']-3,x['x1']+3,x['y1']+3) for x in T if x['color']!='#ffffff']
res=build('c12b',P,T,exc,'capo12_fig2.svg',dark_col='#7a7a7a',red_col='auto',dlum=234,dsat=40,eps=1.1,ow=0.9)
s=open('capo12_fig2.svg').read()
lab=''.join(label_svg(dict(L, ang=-90),'DF') for L in light_labels(P))
s=s.replace('</svg>',lab+'\n</svg>'); open('capo12_fig2.svg','w').write(s); print(res)
open('texts_c12b.txt','w').write('\n'.join(f"{x['s']}\t{x['x0']}\t{x['y0']}\t{x['x1']}\t{x['y1']}\t{x['fs']:.1f}" for x in T))
