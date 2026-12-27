from common import *
AZ=(10,186,238); RED=(235,64,76)
def W(box,s,**k):
    if s=='DF': k.setdefault('size',9)
    return T(box,s,WH,bg=AZ,w=500,keep_border=True,**k)
text=[W((584,848,636,880),'CP2'),W((568,888,650,920),'v.v. +3°'),W((530,924,690,956),'Centro davanti'),
      W((864,832,916,864),'CP2'),W((848,870,930,902),'v.v. +3°'),W((830,908,946,940),'Fianchetto'),W((788,586,824,624),'DF',rot=-90),
      W((1064,214,1112,246),'CP2'),W((1048,252,1128,284),'v.v. +3°'),W((1016,290,1158,322),'Paramontura'),
      T((262,166,416,236),['Mappa','del davanti'],GREY,w=400,wfit=1.1),T((846,170,1000,240),['Sagome','del davanti'],GREY,w=400,wfit=1.1)]
CFGS=[dict(n=28,src=M%28,out=OUT%28,text=text,min_size=8,
 fills=[dict(name='azzurro',rgb=AZ,eps=1.4,minarea=250)],
 lines=[dict(name='grigio',rgb=GREY,tol=45,tmin=0.2,hair=True,sat=(0,220),minlen=3,mincomp=10,spur=6,eps=1.4,dots=False,inside=3.5),
        dict(name='grigio_w',rgb=GREY,tol=45,tmin=0.2,hair=True,sat=(0,25),minlen=3,mincomp=10,spur=6,eps=1.4,dots=False,only_white=True,blobs=4),
        dict(name='rosso',rgb=RED,hue=(0,1,40),gb=28,hair=True,tol=60,tmin=0.2,minlen=1.5,mincomp=6,spur=4,eps=0.8,dots=False,only_white=True)])]
