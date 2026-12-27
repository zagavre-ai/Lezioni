from common import *
AZ=(10,186,238); RED=(235,64,76)
def W(box,s,**k):
    if s=='DF': k.setdefault('size',9)
    return T(box,s,WH,bg=AZ,w=500,keep_border=True,**k)
text=[W((626,842,676,870),'CP2'),W((610,880,694,910),'v.v. +3°'),W((594,918,710,950),'Fianchetto'),W((654,652,690,692),'DF',rot=-90),
      W((894,828,946,858),'CP2'),W((880,868,962,900),'v.v. +3°'),W((846,906,996,938),'Parte centrale'),W((858,566,894,604),'DF',rot=-90),
      W((1112,392,1166,422),'CP2'),W((1098,430,1180,462),'v.v. +3°'),W((1068,468,1210,500),'Paramontura'),W((1204,388,1238,426),'DF',rot=-90),
      T((118,1018,338,1056),'Mappa del dietro',GREY,w=400,wfit=1.1),T((794,1018,1032,1056),'Sagome del dietro',GREY,w=400,wfit=1.1)]
CFGS=[dict(n=27,src=M%27,out=OUT%27,text=text,min_size=8,
 fills=[dict(name='azzurro',rgb=AZ,eps=1.4,minarea=250)],
 lines=[dict(name='grigio',rgb=GREY,tol=45,tmin=0.2,hair=True,sat=(0,220),minlen=3,mincomp=10,spur=6,eps=1.4,dots=False,inside=3.5),
        dict(name='grigio_w',rgb=GREY,tol=45,tmin=0.2,hair=True,sat=(0,25),minlen=3,mincomp=10,spur=6,eps=1.4,dots=False,only_white=True,blobs=4),
        dict(name='rosso',rgb=RED,hue=(0,1,40),gb=28,hair=True,tol=60,tmin=0.2,minlen=1.5,mincomp=6,spur=4,eps=0.8,dots=False,only_white=True)])]
