from common import *
PK=(237,110,166); RED=(235,64,76)
def C(box,s,**k): return T(box,s,GREY,w=400,wfit=1.1,**k)
text=[C((158,1138,480,1172),'Mappa di trasformazione'),C((800,1138,1230,1204),['Sagome delle fodere del davanti,','del fianchetto e dell’interno tasca'])]
LN=dict(rgb=GREY,tol=45,tmin=0.2,hair=True,minlen=3,mincomp=10,dots=False,spur=6)
CFGS=[dict(n=20,src=M%20,out=OUT%20,text=text,min_size=11,
 fills=[dict(name='rosa',rgb=PK,eps=1.4)],
 lines=[dict(name='grigio_in',sat=(0,220),inside=3.5,**LN),
        dict(name='grigio',sat=(0,25),only_white=True,**LN),
        dict(name='rosso',rgb=RED,hue=(0,1,40),gb=28,hair=True,tol=60,tmin=0.2,minlen=1.5,mincomp=6,spur=4,eps=0.8,dots=False,only_white=True,width=0.9)])]
