from common import *
OR=(239,125,37); BK=(0,0,0)
text=[T((116,2,180,28),'PLAT',OR,w=700,tol=80),
      T((112,616,180,640),'DAVANTI',GREY,w=400,wfit=1.1),
      T((112,1210,182,1238),'DIETRO',GREY,w=400,wfit=1.1)]
CFGS=[dict(n=21,src=M%21,out=OUT%21,text=text,min_size=10,fills=[],
 lines=[dict(name='nero',rgb=BK,tol=60,tmin=0.18,hair=True,sat=(0,40),minlen=2,mincomp=8,spur=5,eps=1.6,sm=5,blobs=3,dots=False,only_white=True)])]
