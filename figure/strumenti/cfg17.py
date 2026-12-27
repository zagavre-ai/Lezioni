import math
M='/tmp/claude-0/s/751120197615/scratchpad/z/p/ppt/media/image%d.png'
def b2(x0,y0,x1,y1): return (int(x0//2),int(y0//2),int(math.ceil(x1/2)),int(math.ceil(y1/2)))
GREY=(111,111,110); BLUE=(0,160,229); WH=(255,255,255)
def T(box,s,ink,color=None,w=400,**k):
    d=dict(box=b2(*box),s=s,ink=ink,color=color or ink,bg=WH,weight=w); d.update(k); return d
text=[]
for s,bx in [('E5',(866,20,894,42)),('E4',(836,52,866,74)),('E3',(972,90,1002,114)),('A1',(812,188,840,210)),('F3',(720,230,750,254)),('F4',(736,278,766,300)),('F1',(834,360,862,382)),('B2',(660,515,690,539)),('C3',(657,638,688,662)),('C2',(656,745,688,769))]:
    text.append(T(bx,s,BLUE,w=500,tol=80,tmin=0.12,grow=2,size=10,**({'at':(433,19.5)} if s=='E5' else {})))
for s,bx in [('A2',(758,174,789,196)),('E2',(901,84,932,106)),('E1',(869,166,897,188)),('E',(931,173,952,195)),('F',(808,274,828,296)),('F2',(722,320,750,344)),('B1',(764,506,794,529)),('B',(804,508,824,529)),('H',(1054,532,1076,554)),('C1',(764,738,794,760)),('C',(804,739,824,760)),('H1',(1044,737,1075,760))]:
    text.append(T(bx,s,GREY,w=500,tol=70,tmin=0.12,grow=2,size=10,**({'at':(466,96),'color':BLUE} if s=='E' else {'at':(405,146)} if s=='F' else {})))
for s,bx in [(['Mappa parziale del davanti','senza il revers risvoltato'],(130,816,486,884)),(['Tracciato parziale del davanti del cappotto','a doppio petto'],(684,816,1230,884))]:
    text.append(T(bx,s,GREY,w=400,tol=90,tmin=0.1,grow=2))
CFGS=[dict(n=17,src=M%17,out='/home/user/Lezioni/figure/fig17.svg',text=text,fills=[],
 lines=[dict(name='grigio',rgb=GREY,tol=40,tmin=0.2,only_white=True,hair=True,minlen=4,sat=(0,20),blobs=4,dots=False),
        dict(name='rosso',rgb=(236,66,80),width=0.9,hue=(0,1,40),hair=True,only_white=True,tol=60,tmin=0.2,minlen=1.5,mincomp=6,spur=4,eps=0.8,dots=False),
        dict(name='verde',rgb=(138,199,131),width=0.9,hue=(1,0,14),hair=True,only_white=True,tol=40,tmin=0.2,minlen=1.5,mincomp=6,spur=4,eps=0.8,dots=False),
        dict(name='azzurro',rgb=BLUE,hue=(2,0,50),tol=50,tmin=0.4,minlen=3,mincomp=6,spur=4,dots=False)])]
