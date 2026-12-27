from common import *
OR=(239,125,37); RD=(230,5,15); BK=(0,0,0); DV=(203,190,170)
par=['Valore della vestibilità: v.v. +3°','(valore indicativo; la vestibilità','va di volta in volta messa in','relazione al tessuto scelto)']
text=[T((4,12,76,52),'Plat',OR,w=700,tol=90,wfit=1.05),
      T((566,12,1094,52),'Rappresentazione dei volumi',OR,w=700,tol=90,wfit=1.05),
      T((56,148,164,176),'DAVANTI',GREY,w=400,wfit=1.1),
      T((56,664,146,692),'DIETRO',GREY,w=400,wfit=1.1),
      T((566,1088,1094,1258),par,(20,20,20),w=400,tol=90,block=True,wfit=1.05)]
CFGS=[dict(n=25,src='/tmp/claude-0/s/751120197615/scratchpad/img25_nogrid.png',out=OUT%25,text=text,min_size=12,fills=[],
 lines=[dict(name='nero',rgb=BK,tol=60,tmin=0.18,hair=True,sat=(0,40),notred=30,minlen=2,mincomp=8,spur=6,eps=1.6,sm=4,blobs=3,dots=False,only_white=True),
        dict(name='rosso',rgb=RD,hue=(0,2,60),gb=70,tol=60,tmin=0.2,hair=True,only_white=True,minlen=2,mincomp=8,spur=5,eps=1.4,sm=4,dots=False),
        dict(name='divisore',rgb=DV,hue=(0,2,15),sat=(14,70),tol=40,tmin=0.2,hair=True,only_white=True,minlen=20,mincomp=40,spur=8,eps=1.4,dots=False)])]
