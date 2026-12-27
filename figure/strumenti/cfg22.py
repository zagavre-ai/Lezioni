from common import *
OR=(239,125,37); LB=(159,218,246); PK=(244,181,209); DB=(0,153,222); PKO=(204,112,145); TX=(64,64,64)
lines=['Si ricopia sia la parte destra che la sinistra della sagoma del dietro per inserire in','modo differenziato lo spacco sormontato.',
'Si ricopia in doppio o a specchio la sagoma del carré dietro.',
'Si ricopiano le sagome del davanti, del fianchetto, della paramontura davanti e','dell’interno tasca.',
'Si ricopiano le sagome delle fodere delle due parti del dietro, del davanti, del fian-','chetto e dell’interno tasca.',
'Si inseriscono i relativi diritto filo.',
'Si aggiunge 1 cm di cucitura ai girocolli, alle spalle e allo spacco della parte sinistra','del dietro.',
'Si aggiunge 1 cm di cucitura lungo tutto il perimetro delle sagome del carré dietro e','della sua fodera, della fodera delle due parti del dietro, del davanti e del fianchetto','e delle loro relative fodere, della paramontura davanti, dell’interno tasca e della sua','relativa fodera.',
'Si aggiungono 5 cm per l’orlo alle due parti del dietro, al davanti, al fianchetto e alla','paramontura davanti.',
'Si riportano le tacche come mostrato in figura.']
text=[T((86,0,816,30),'SAGOME DEL CAPPOTTO A DOPPIO PETTO CON REVERS A LANCIA',OR,w=800,tol=90,wfit=1.05),
      T((14,1030,904,1442),lines,TX,w=400,tol=90,block=True,wfit=1.05)]
CFGS=[dict(n=22,src=M%22,out=OUT%22,text=text,min_size=0,
 fills=[dict(name='celeste',rgb=LB,eps=1.4,minarea=250,grow_under=4,cut_white=5),dict(name='rosa',rgb=PK,eps=1.4,minarea=250,grow_under=4,cut_white=5),dict(name='blu',rgb=DB,eps=1.0,sm=1,ring=15,wscale=0.5,near=1,near_d=64,ring_rgb=(17,142,187)),dict(name='rosa_bordo',rgb=PKO,eps=1.2,ring=15,thick=False,wscale=0.5,near=2,near_d=40,ring_rgb=(190,95,135))],
 lines=[dict(name='grigio',rgb=(86,88,90),tol=50,tmin=0.2,hair=True,sat=(0,90),inside=6,minlen=3,mincomp=10,spur=6,eps=1.4,dots=False),
        dict(name='arancio',rgb=OR,hue=(0,2,100),tol=60,tmin=0.3,hair=True,only_white=True,minlen=1,mincomp=6,dots=True,spur=3)])]
