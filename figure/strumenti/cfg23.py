from common import *
OR=(239,125,37); LB=(158,218,246); DB=(0,153,222); RD=(227,5,19); TX=(64,64,64); LNK=(60,72,84)
lines=['Si ricopia la sagoma del sottocolletto estraendola dalla mappa (1); si riporta la tacca d’incontro con la cucitura della','spalla e il diritto filo, che risulta sbieco sul centro dietro.',
'Si aggiunge 1 cm di cucitura lungo tutto il perimetro della sagoma del sottocolletto (2), ottenendo la sagoma indu-','strializzata.',
'Si ricopia la sagoma del sottocolletto e si aumenta di 3 mm la parte esterna (3); anche sulla punta si aggiungono 3','mm fino ad arrivare a zero nella zona dell’attaccatura.',
'Si riporta la tacca del sottocolletto e si ottiene la sagoma del sopracolletto (4).',
'Si ricopia in doppio o a specchio sul centro dietro la sagoma del sopracolletto (5). Si ha un raddoppio delle tacche. Si','inserisce il diritto filo (centro dietro).',
'Si aggiunge 1 cm di cucitura lungo tutto il perimetro della sagoma del sopracolletto (6), ottenendo la sagoma indu-','strializzata.']
text=[T((306,4,942,30),'SAGOME DEL COLLETTO DEL CAPPOTTO A DOPPIO PETTO',OR,w=800,tol=90,wfit=1.05)]
for s,bx in [('1',(560,214,590,248)),('2',(1024,212,1058,246)),('3',(566,460,598,494)),('4',(1036,462,1068,496)),('5',(976,660,1008,696)),('6',(998,892,1032,928))]:
    text.append(T(bx,s,RD,w=800,tol=90,keep_border=True,size=14,bg=(LB if s!='3' else WH)))
text.append(T((14,1080,1240,1348),lines,TX,w=400,tol=90,block=True,wfit=1.05))
CFGS=[dict(n=23,src=M%23,out=OUT%23,text=text,min_size=0,
 fills=[dict(name='celeste',rgb=LB,eps=1.4,minarea=250,close_k=9),dict(name='blu',rgb=DB,eps=1.2,minarea=250)],
 lines=[dict(name='grigio',rgb=LNK,tol=60,tmin=0.2,hair=True,sat=(0,110),notred=25,minlen=3,mincomp=10,spur=6,eps=1.4,dots=False,inside=0),
        dict(name='rosso',rgb=RD,width=0.9,hue=(0,2,60),gb=60,tol=60,tmin=0.25,hair=True,only_white=True,minlen=1.5,mincomp=6,spur=4,eps=0.8,dots=False),
        dict(name='arancio',rgb=OR,hue=(0,2,100),tol=60,tmin=0.3,hair=True,only_white=True,minlen=1,mincomp=6,dots=True,spur=3)])]
