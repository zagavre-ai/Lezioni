from common import *
AZ=(10,186,238)
def W(box,s,**k):
    if s=='DF': k.setdefault('size',9)
    return T(box,s,WH,bg=AZ,w=500,keep_border=True,**k)
text=[
 W((116,256,184,285),'CP1a'),W((104,296,180,324),'v.v. +6°'),W((101,336,183,364),'Davanti'),W((66,456,98,496),'DF',rot=-90),
 W((360,634,404,660),'CP1a'),W((352,672,412,699),'v.v. +6°'),W((339,712,425,739),'Fianchetto'),W((347,502,381,541),'DF',rot=-90),
 W((558,615,600,642),'CP1a'),W((549,653,608,680),'v.v. +6°'),W((539,692,619,737),['Paramont.','davanti']),W((548,449,583,488),'DF',rot=-90),
 W((769,608,811,634),'CP1a'),W((760,646,819,673),'v.v. +6°'),W((759,685,818,729),['Interno','tasca']),W((727,646,758,688),'DF',rot=-90),
 T((689,394,940,422),'Sagome del davanti',GREY,w=400,wfit=1.3),
]
CFGS=[dict(n=18,min_size=8,src=M%18,out=OUT%18,text=text,
 fills=[dict(name='azzurro',rgb=AZ,eps=1.4)],
 lines=[dict(name='grigio',rgb=GREY,tol=45,tmin=0.2,hair=True,minlen=3,mincomp=10,dots=False,spur=6,eps=1.4)])]
