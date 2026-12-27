from common import *
PK=(237,110,166); RED=(235,64,76)
def C(box,s,**k): return T(box,s,GREY,w=400,wfit=1.1,**k)
text=[C((52,1060,250,1124),['Mappa di','trasformazione']),C((346,1060,610,1124),['Sagoma della fodera','del dietro sinistra']),
      C((702,1060,900,1124),['Mappa di','trasformazione']),C((996,1060,1260,1124),['Sagoma della fodera','del dietro destra'])]
LN=dict(rgb=GREY,tol=45,tmin=0.2,hair=True,minlen=3,mincomp=10,dots=False,spur=6)
CFGS=[dict(n=19,src=M%19,out=OUT%19,text=text,min_size=11,
 fills=[dict(name='rosa',rgb=PK,eps=1.4)],
 lines=[dict(name='grigio_in',sat=(0,220),inside=3.5,**LN),
        dict(name='grigio',sat=(0,25),only_white=True,blobs=4,**LN),
        dict(name='rosso',rgb=RED,hue=(0,1,40),gb=28,hair=True,tol=60,tmin=0.2,minlen=1.5,mincomp=6,spur=4,eps=0.8,dots=False,only_white=True,width=0.9)])]
