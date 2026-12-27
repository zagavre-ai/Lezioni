import sys; sys.path.insert(0,'.')
from tr import *
im=load('../w/fig/c11_a.png'); H,W=im.shape[:2]; M=masks(im)
T=[]
def t(box,s,**k): T.append(text_el(im,box,s,**k))
t((0,0,100,25),'Plat',mode='color',weight=800)
t((240,0,470,25),'Rappresentazione',mode='color',weight=800)
t((240,25,470,45),'dei volumi',mode='color',weight=800)
t((0,276,120,296),'DAVANTI',weight=600)
t((0,560,120,580),'DIETRO',weight=600)
t((240,526,470,545),'Valore della vestibilità:',weight=500)
t((240,548,470,569),'v.v. 0° (indicativa, essa va',weight=500)
t((240,570,470,591),'messa in relazione al tipo',weight=500)
t((240,592,470,610),'di tessuto scelto)',weight=500)
ex=[(x['x0']-1,x['y0']-1,x['x1']+1,x['y1']+1) for x in T]
dark=region(M['dark'],ex); red=region(M['red'],ex)
d,n1=stroke_layer(dark,'#161616',im=im,kind='dark',step=0.25,wscale=0.8); r,n2=stroke_layer(red,'#c8202a',im=im,kind='red',step=0.25,wscale=0.8)
print(n1,n2)
body=d+r+'<g>'+''.join(text_svg(x) for x in T)+'</g>'
open('capo11_fig1.svg','w').write(svg_doc(W,H,body))

open('texts_c11a.txt','w').write('\n'.join(f"{x['s']}\t{x['x0']}\t{x['y0']}\t{x['x1']}\t{x['y1']}\t{x['fs']:.1f}" for x in T))
